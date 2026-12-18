# Project Structure

Complete file structure of the AI-Driven ID Scanning System.

```
id-scanning-system/
│
├── backend/                          # Backend application
│   ├── app/                         # Main application package
│   │   ├── __init__.py             # Package initialization
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── database.py             # Database configuration
│   │   │
│   │   ├── models/                 # Database models
│   │   │   ├── __init__.py
│   │   │   ├── user.py            # User model
│   │   │   └── guest.py           # Guest, IDScan, BlacklistEntry, SecurityEvent models
│   │   │
│   │   ├── routers/               # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── auth.py            # Authentication endpoints
│   │   │   ├── scanning.py        # ID scanning endpoints
│   │   │   ├── blacklist.py       # Blacklist management endpoints
│   │   │   ├── admin.py           # Admin dashboard endpoints
│   │   │   └── security.py        # Security events endpoints
│   │   │
│   │   ├── services/              # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py    # Authentication service
│   │   │   ├── id_scanner.py      # AI/OCR ID scanning service
│   │   │   ├── blacklist_service.py # Blacklist verification service
│   │   │   └── security_service.py  # Security event logging
│   │   │
│   │   ├── schemas/               # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── auth.py           # Authentication schemas
│   │   │   ├── scanning.py       # ID scanning schemas
│   │   │   └── blacklist.py      # Blacklist schemas
│   │   │
│   │   └── utils/                # Utility functions
│   │       ├── __init__.py
│   │       ├── encryption.py     # Data encryption utilities
│   │       └── file_handler.py   # File upload handling
│   │
│   ├── config.py                  # Application configuration
│   ├── requirements.txt           # Python dependencies
│   └── run.py                     # Server run script
│
├── frontend/                       # Frontend web interface
│   ├── index.html                 # Main HTML file
│   ├── css/
│   │   └── style.css             # Stylesheet
│   └── js/
│       └── app.js                # Frontend JavaScript
│
├── database/                       # Database initialization
│   └── init_db.py                # Database setup script
│
├── tests/                         # Test files
│   ├── __init__.py
│   └── test_auth.py              # Authentication tests
│
├── docs/                          # Documentation
│   ├── SETUP.md                  # Detailed setup guide
│   └── API.md                    # API documentation
│
├── .gitignore                     # Git ignore rules
├── LICENSE                        # MIT License
├── README.md                      # Main project documentation
├── QUICKSTART.md                  # Quick start guide
├── CONTRIBUTING.md                # Contribution guidelines
├── SECURITY.md                    # Security policy
├── CHANGELOG.md                   # Version changelog
├── PROJECT_SUMMARY.md             # Project overview
├── PROJECT_STRUCTURE.md           # This file
├── env.example                    # Environment variables example
└── run.py                         # Root run script
```

## Key Components

### Backend (`backend/`)
- **FastAPI Application**: Modern Python web framework
- **Database Models**: SQLAlchemy ORM models
- **API Routes**: RESTful API endpoints
- **Services**: Business logic and AI/ML processing
- **Utilities**: Helper functions for encryption and file handling

### Frontend (`frontend/`)
- **Single Page Application**: Modern HTML/CSS/JS interface
- **Responsive Design**: Works on desktop and mobile
- **Real-time Updates**: Dynamic content loading

### Database (`database/`)
- **Initialization Script**: Sets up database and default admin user

### Documentation (`docs/`)
- **Setup Guide**: Detailed installation instructions
- **API Documentation**: Complete API reference

## File Count

- **Backend Files**: ~20 Python files
- **Frontend Files**: 3 files (HTML, CSS, JS)
- **Documentation**: 8 markdown files
- **Configuration**: 3 files
- **Total**: ~35 files

## Dependencies

### Backend
- FastAPI, Uvicorn
- SQLAlchemy
- Pydantic
- OpenCV, Tesseract OCR
- JWT authentication
- Cryptography

### Frontend
- Vanilla JavaScript (no framework)
- Font Awesome icons
- Modern CSS

## Database Tables

1. `users` - System users
2. `guests` - Guest information
3. `id_scans` - ID scan records
4. `blacklist_entries` - Blacklist entries
5. `security_events` - Security event logs

