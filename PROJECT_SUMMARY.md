# Project Summary: AI-Driven ID Scanning System

## Overview

This is a comprehensive AI-driven ID scanning system developed for hotel security. The system provides automated guest screening, blacklist verification, and enhanced security measures through advanced OCR and machine learning capabilities.

## Key Features

### 1. AI-Powered ID Scanning
- **OCR Engine**: Uses Tesseract OCR for text extraction from ID documents
- **Image Processing**: OpenCV-based image preprocessing and enhancement
- **Field Extraction**: Automatically extracts name, ID number, date of birth, nationality, and address
- **Document Validation**: ML-based document authenticity verification
- **Confidence Scoring**: Provides confidence scores for extracted data

### 2. Blacklist Verification
- **Local Blacklist**: Database-driven blacklist management
- **External API Integration**: Support for external blacklist API services
- **Real-time Screening**: Automatic blacklist checking during ID scanning
- **Severity Levels**: Categorizes blacklist entries by severity (low, medium, high, critical)
- **Management Interface**: Full CRUD operations for blacklist entries

### 3. Security Features
- **Authentication**: JWT-based secure authentication
- **Authorization**: Role-based access control (admin/user)
- **Encryption**: Data encryption at rest for sensitive information
- **Audit Logging**: Comprehensive security event logging
- **Network Security**: CORS protection and secure API endpoints
- **Input Validation**: Comprehensive input sanitization

### 4. Guest Management
- **Guest Database**: Complete guest information management
- **Scan History**: Track all ID scans per guest
- **Status Tracking**: Monitor guest status (active, blacklisted)
- **Search Functionality**: Search and filter guests
- **Guest Profiles**: Detailed guest information views

### 5. Admin Dashboard
- **Statistics**: System-wide statistics and metrics
- **Security Events**: View and monitor security events
- **User Management**: Admin user management capabilities
- **System Monitoring**: Real-time system health monitoring

## Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: SQLite (default), PostgreSQL (production-ready)
- **ORM**: SQLAlchemy
- **Authentication**: JWT (python-jose)
- **OCR**: Tesseract OCR (pytesseract)
- **Image Processing**: OpenCV, Pillow
- **Encryption**: Cryptography library

### Frontend
- **HTML5/CSS3**: Modern, responsive design
- **JavaScript**: Vanilla JS (no framework dependencies)
- **UI/UX**: Clean, professional interface
- **Icons**: Font Awesome

## Project Structure

```
id-scanning-system/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── database.py          # Database configuration
│   │   ├── models/              # Database models
│   │   ├── routers/             # API endpoints
│   │   ├── services/            # Business logic
│   │   ├── schemas/             # Pydantic schemas
│   │   └── utils/               # Utility functions
│   ├── config.py                # Configuration settings
│   ├── requirements.txt         # Python dependencies
│   └── run.py                   # Run script
├── frontend/
│   ├── index.html              # Main HTML file
│   ├── css/
│   │   └── style.css           # Stylesheet
│   └── js/
│       └── app.js              # Frontend JavaScript
├── database/
│   └── init_db.py              # Database initialization
├── tests/                      # Test files
├── docs/                       # Documentation
├── README.md                   # Main documentation
├── LICENSE                     # MIT License
└── .gitignore                 # Git ignore rules
```

## Installation & Setup

1. **Prerequisites**: Python 3.9+, Tesseract OCR
2. **Install Dependencies**: `pip install -r backend/requirements.txt`
3. **Configure**: Copy `env.example` to `.env` and configure
4. **Initialize Database**: `python database/init_db.py`
5. **Run Server**: `cd backend && python run.py`
6. **Access Frontend**: Open `frontend/index.html` in browser

## Default Credentials

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **IMPORTANT**: Change default password immediately after first login!

## API Endpoints

- Authentication: `/api/v1/auth/*`
- ID Scanning: `/api/v1/scan/*`
- Guest Management: `/api/v1/guests/*`
- Blacklist: `/api/v1/blacklist/*`
- Security: `/api/v1/security/*`
- Admin: `/api/v1/admin/*`

Full API documentation available at `/docs` when server is running.

## Security Considerations

- All passwords are hashed using bcrypt
- JWT tokens for secure authentication
- Data encryption for sensitive information
- Input validation on all endpoints
- CORS protection
- Secure file upload handling
- Comprehensive audit logging

## Development

- **Language**: Python 3.9+
- **Framework**: FastAPI
- **Database**: SQLAlchemy ORM
- **Testing**: Pytest
- **Code Style**: PEP 8

## License

MIT License - Open source and free to use

## Author

**bunnyhp**
- GitHub: [@bunnyhp](https://github.com/bunnyhp)

## Acknowledgments

- Developed for a hotel
- Built with FastAPI, OpenCV, Tesseract OCR
- Open-source community contributions welcome

## Future Enhancements

Potential future improvements:
- Face recognition integration
- Advanced ML models for document validation
- Mobile app support
- Real-time notifications
- Advanced analytics and reporting
- Multi-language support
- Integration with hotel management systems

