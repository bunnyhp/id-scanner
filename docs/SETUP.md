# Setup Guide

## Prerequisites

Before setting up the ID Scanning System, ensure you have the following installed:

- **Python 3.9+**: [Download Python](https://www.python.org/downloads/)
- **Tesseract OCR**: Required for text extraction from ID documents
  - Windows: Download from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
  - macOS: `brew install tesseract`
  - Linux: `sudo apt-get install tesseract-ocr`

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/bunnyhp/id-scanning-system.git
cd id-scanning-system
```

### 2. Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
# Copy example environment file
cp env.example .env

# Edit .env with your settings
# Important: Change SECRET_KEY and ENCRYPTION_KEY for production!
```

### 5. Initialize Database

```bash
python database/init_db.py
```

This will:
- Create all database tables
- Create a default admin user (username: `admin`, password: `admin123`)
- **Important**: Change the default password after first login!

### 6. Run the Application

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### 7. Access the Frontend

Open `frontend/index.html` in your web browser, or use a local server:

```bash
cd frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

## Configuration

### Database

By default, the system uses SQLite. For production, consider using PostgreSQL:

```env
DATABASE_URL=postgresql://user:password@localhost/hotel_security
```

### Security Keys

Generate secure keys for production:

```bash
# Generate SECRET_KEY
openssl rand -hex 32

# Generate ENCRYPTION_KEY (32 characters)
openssl rand -base64 32
```

### Tesseract OCR

If Tesseract is not in your PATH, specify the path in `.env`:

```env
TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
```

## Troubleshooting

### Tesseract Not Found

- Ensure Tesseract is installed and in your PATH
- Or set `TESSERACT_CMD` in `.env`

### Database Errors

- Ensure the database directory is writable
- For SQLite, check file permissions
- For PostgreSQL, verify connection string

### Port Already in Use

- Change the port in the uvicorn command
- Update `API_BASE_URL` in `frontend/js/app.js`

## Next Steps

1. Log in with the default admin credentials
2. Change the admin password
3. Configure blacklist API (if applicable)
4. Test ID scanning functionality
5. Review security settings

## Production Deployment

For production deployment:

1. Use a production WSGI server (e.g., Gunicorn)
2. Set up HTTPS/SSL
3. Configure proper CORS origins
4. Use environment variables for all secrets
5. Set up database backups
6. Configure logging and monitoring
7. Review and update security settings

