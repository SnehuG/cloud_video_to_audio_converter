
import os
import shutil
import subprocess
import uuid
from pathlib import Path

from flask import (
    Flask, render_template, request,
    send_file, flash, redirect, url_for
)
from werkzeug.utils import secure_filename

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "converted"

UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {
    ".mp4", ".mov", ".mkv", ".webm",
    ".avi", ".mpeg", ".mpg"
}

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        uploaded = request.files.get("video")

        if not uploaded or uploaded.filename == "":
            flash("Please select a video file.")
            return redirect(url_for("index"))

        filename = secure_filename(uploaded.filename)
        extension = Path(filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            flash("Unsupported video format.")
            return redirect(url_for("index"))

        job_id = uuid.uuid4().hex

        input_path = UPLOAD_DIR / (
            job_id + extension
        )

        output_path = OUTPUT_DIR / (
            Path(filename).stem + "-" +
            job_id[:8] + ".mp3"
        )

        uploaded.save(input_path)

        ffmpeg = shutil.which("ffmpeg")

        if not ffmpeg:
            input_path.unlink(missing_ok=True)
            flash("FFmpeg is not installed.")
            return redirect(url_for("index"))

        command = [
            ffmpeg,
            "-y",
            "-i", str(input_path),
            "-vn",
            "-codec:a", "libmp3lame",
            "-q:a", "2",
            str(output_path)
        ]

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode != 0:
                output_path.unlink(missing_ok=True)
                flash("Audio conversion failed.")
                return redirect(url_for("index"))

            return send_file(
                output_path,
                as_attachment=True,
                download_name=output_path.name,
                mimetype="audio/mpeg"
            )

        finally:
            input_path.unlink(missing_ok=True)

    return render_template("index.html")


if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
