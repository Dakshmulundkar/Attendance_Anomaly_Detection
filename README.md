# Attendance Analysis System

An intelligent attendance tracking and analysis system that uses Google's Gemini AI to process handwritten attendance sheets and identify attendance anomalies.

## Features

- AI-powered OCR for handwritten attendance sheets
- Attendance tracking and analysis
- Defaulter identification
- Anomaly detection for duplicate entries
- Interactive dashboard with visual reports
- RESTful API for integration

## Tech Stack

- **Backend**: Python, Flask
- **AI/ML**: Google Gemini API
- **Frontend**: HTML, CSS, JavaScript
- **Data Processing**: Pandas, NumPy
- **Image Processing**: Pillow (PIL)

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- pip (Python package manager)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd attendance-analysis-system
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the root directory with the following variables:
   ```env
   GOOGLE_API_KEY=your_google_gemini_api_key
   SECRET_KEY=your_secret_key_for_flask_sessions
   ```

## Usage

1. Start the development server:
   ```bash
   python app.py
   ```

2. Access the application in your browser at `http://localhost:5000`

## API Endpoints

- `POST /api/upload` - Upload attendance sheet (PDF)
- `POST /api/process` - Process attendance image
- `POST /api/login` - User authentication
- `POST /api/logout` - User logout
- `GET /api/user` - Get current user info

## Deployment

This application can be deployed on platforms like Render, Heroku, or similar cloud services that support Python applications.

### Render Deployment

1. Fork this repository to your GitHub account
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Configure the following environment variables in Render:
   - `GOOGLE_API_KEY` - Your Google Gemini API key
   - `SECRET_KEY` - A secure secret key for Flask sessions
5. Set the build command to: `pip install -r requirements.txt`
6. Set the start command to: `gunicorn app:app`
7. Add the following environment variables in Render:
   ```
   PYTHON_VERSION=3.9
   ```

### Heroku Deployment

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

### Docker Deployment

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

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.