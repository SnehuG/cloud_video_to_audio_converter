# cloud_video_to_audio_converter
A web-based audio conversion application built using Python Flask, HTML, CSS, Docker and FFmpeg.

The application allows users to upload video files and convert their audio into MP3 format. Users can then download the converted audio file.

## Features
Upload video files through a web interface.
Convert video files into MP3 format.
Supports MP4, MOV, MKV, WEBM, AVI, MPEG and MPG.
Download converted MP3 files.
FFmpeg-based audio conversion.
Docker-based application deployment.
Can be deployed on AWS EC2.

## Run the Project Locally

Step 1: Clone the repository
git clone https://github.com/YOUR_USERNAME/cloud_video_to_audio_converter.git

Step 2: Open the project folder
cd cloud_video_to_audio_converter

Step 3: Create a virtual environment
python -m venv venv

Step 4: Activate the virtual environment
Windows PowerShell:
.\venv\Scripts\Activate.ps1

Step 5: Install dependencies
pip install -r requirements.txt

Step 6: Install FFmpeg
Make sure FFmpeg is installed and available in your system PATH.

Step 7: Run the application
python app.py

Open your browser:
http://127.0.0.1:5000/

Docker Deployment
Build the Docker image:
docker build -t cloud_video_to_audio_converter .

Run the Docker container:
docker run -d -p 10000:10000 -e PORT=10000 --name cloud_video_to_audio_converter cloud_video_to_audio_converter

Open:
http://localhost:10000/

## AWS EC2 Deployment
The application can be deployed on an AWS EC2 Ubuntu instance using Docker.
Deployment overview:
Launch an Ubuntu EC2 instance.
Install Docker and Git.
Clone this GitHub repository.
Build the Docker image.
Run the Docker container.
Configure the required EC2 security group rules.
Access the application using the EC2 public IPv4 address.

## How It Works
The user opens the Cloud Audio Converter website.
The user uploads a supported video file they own or are authorized to convert.
Flask receives the uploaded file.
FFmpeg extracts and converts its audio into MP3 format.
The converted MP3 file is provided for download.
