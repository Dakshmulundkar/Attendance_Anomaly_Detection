# Deployment Guide

This document provides instructions for deploying the Attendance Analysis System to various hosting platforms.

## Supported Deployment Platforms

1. Render (Recommended)
2. Heroku
3. Docker
4. Traditional VPS/Server

## Environment Variables

Before deploying, make sure to set the following environment variables:

- `GOOGLE_API_KEY` - Your Google Gemini API key
- `SECRET_KEY` - A secure secret key for Flask sessions
- `UPLOAD_FOLDER` - (Optional) Path to upload directory (default: 'uploads')
- `MAX_CONTENT_MB` - (Optional) Maximum upload size in MB (default: 16)
- `CORS_ORIGINS` - (Optional) Comma-separated list of allowed CORS origins

## Deploying to Render

1. Fork this repository to your GitHub account
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Configure the environment variables mentioned above
5. Render will automatically detect the [Procfile](Procfile) and use the correct start command
6. The build will automatically install dependencies from [requirements.txt](requirements.txt)

### Render Environment Configuration

In the Render dashboard, set the following:
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Environment Variables:
  - `GOOGLE_API_KEY` = your_api_key_here
  - `SECRET_KEY` = your_secure_secret_key
  - `PYTHON_VERSION` = 3.9

## Deploying to Heroku

1. Install the Heroku CLI
2. Log in to Heroku: `heroku login`
3. Create a new app: `heroku create your-app-name`
4. Set environment variables:
   ```
   heroku config:set GOOGLE_API_KEY=your_api_key_here
   heroku config:set SECRET_KEY=your_secure_secret_key
   ```
5. Deploy the app:
   ```
   git push heroku main
   ```

## Deploying with Docker

1. Build the Docker image:
   ```
   docker build -t attendance-analysis .
   ```

2. Run the container:
   ```
   docker run -p 5000:5000 \
     -e GOOGLE_API_KEY=your_api_key_here \
     -e SECRET_KEY=your_secure_secret_key \
     attendance-analysis
   ```

## Deploying to a VPS or Server

1. Clone the repository to your server
2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set environment variables in a `.env` file or through your system

5. Run the application:
   ```
   gunicorn app:app
   ```

For production use, consider using a process manager like systemd or supervisor to keep the application running.

## Notes for Production

1. Always use a strong SECRET_KEY in production
2. Set proper file permissions for the upload directory
3. Consider using a reverse proxy like Nginx for SSL termination
4. Regularly clean up the uploads directory to prevent disk space issues
5. Monitor logs for errors and usage patterns