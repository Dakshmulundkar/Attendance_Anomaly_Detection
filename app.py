from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_cors import CORS
import os
from datetime import datetime
import processing
from dotenv import load_dotenv, find_dotenv

# Load environment variables
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
if not os.path.exists(dotenv_path):
    dotenv_path = find_dotenv()
load_dotenv(dotenv_path)

app = Flask(__name__, template_folder='templates', static_folder='static')

# Configure CORS
cors_origins = [o.strip() for o in os.getenv('CORS_ORIGINS', '*').split(',')] if os.getenv('CORS_ORIGINS') else '*'
CORS(app, resources={r"/api/*": {"origins": cors_origins}, r"/upload": {"origins": cors_origins}})

# Secret key
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-change-me')

# Ensure the secret key is set for production
if os.getenv('SECRET_KEY') is None:
    print("WARNING: Using default secret key. Set SECRET_KEY in production.")

# Configuration
app.config['UPLOAD_FOLDER'] = os.getenv('UPLOAD_FOLDER', 'uploads')
max_mb = int(os.getenv('MAX_CONTENT_MB', '16'))
app.config['MAX_CONTENT_LENGTH'] = max_mb * 1024 * 1024  # in bytes

# Create uploads directory if it doesn't exist
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Sample user data (simplified for demo)
users = {
    'admin@example.com': {
        'name': 'Admin User',
        'email': 'admin@example.com',
        'password': 'admin123',
        'role': 'teacher'
    }
}


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/login')
def login():
    """Login page"""
    return render_template('login.html')


@app.route('/signup')
def signup():
    """Signup page"""
    return render_template('signup.html')


@app.route('/courses')
def courses_page():
    """Courses page"""
    return render_template('courses.html')


@app.route('/api/login', methods=['POST'])
def api_login():
    """API endpoint for login"""
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if email in users and users[email]['password'] == password:
        session['user'] = {
            'name': users[email]['name'],
            'email': email,
            'role': users[email]['role']
        }
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': session['user']
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Invalid credentials'
        }), 401


@app.route('/api/logout', methods=['POST'])
def api_logout():
    """API endpoint for logout"""
    session.pop('user', None)
    return jsonify({
        'success': True,
        'message': 'Logged out successfully'
    })


@app.route('/api/user')
def api_user():
    """Get current user info"""
    if 'user' in session:
        return jsonify({
            'success': True,
            'user': session['user']
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Not logged in'
        }), 401


@app.route('/api/upload', methods=['POST'])
def api_upload():
    """Handle course material upload"""
    # Skip authentication for demo purposes
    subject_name = request.form.get('subjectName')
    file = request.files.get('pdfUpload')
    
    if not subject_name or not file:
        return jsonify({
            'success': False,
            'message': 'Subject name and file are required'
        }), 400
    
    if file.filename == '':
        return jsonify({
            'success': False,
            'message': 'No file selected'
        }), 400
    
    if file and file.filename.lower().endswith('.pdf'):
        filename = f"{subject_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # For demo, return success (PDF processing would go here)
        return jsonify({
            'success': True,
            'message': 'PDF uploaded successfully',
            'data': {'message': 'PDF processing not implemented in this demo'}
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Only PDF files are allowed'
        }), 400


@app.route('/api/process', methods=['POST'])
def api_process():
    """Process an uploaded attendance image and return structured results."""
    file = request.files.get('file')
    if not file:
        return jsonify({
            'success': False,
            'message': "No file provided"
        }), 400

    if file.filename == '':
        return jsonify({
            'success': False,
            'message': 'No file selected'
        }), 400

    # Save the uploaded file
    name, ext = os.path.splitext(file.filename)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    safe_name = f"{name}_{timestamp}{ext}"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)
    file.save(filepath)

    # Process the file
    try:
        results = processing.process_image(filepath)
        if isinstance(results, dict) and 'error' in results:
            return jsonify({
                'success': False,
                'error': results.get('error')
            }), 400
        return jsonify({
            'success': True,
            'data': results
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Failed to process file: {str(e)}'
        }), 500


@app.route('/upload', methods=['POST'])
def upload():
    """Compatibility endpoint for file upload."""
    return api_process()


@app.route('/health')
def health_check():
    """Health check endpoint for deployment monitoring."""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Attendance Analysis Server Starting...")
    print("📊 Access the dashboard at: http://localhost:5000")
    print("📊 Network access at: http://0.0.0.0:5000")
    print("📊 Login: admin@example.com / admin123")
    print("="*50 + "\n")
    
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', '5000'))
    debug = os.getenv('FLASK_DEBUG', '1') in ('1', 'true', 'True')
    app.run(debug=debug, host=host, port=port)