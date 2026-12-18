# AI-Driven ID Scanning System for Hotel Security

A comprehensive AI-powered ID scanning and verification system designed for hotel security, featuring automated guest screening, blacklist verification, and enhanced security measures.

## 🎯 Features

- **AI-Driven ID Scanning**: Automated ID document recognition and extraction using advanced OCR and machine learning
- **Blacklist Verification**: Real-time screening against security blacklists
- **Secure Network Infrastructure**: Encrypted communications and secure data handling
- **Physical & Digital Security**: Multi-layered security approach
- **Automated Screening**: Streamlined check-in process with instant verification

## 🏗️ Project Structure

```
id/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   ├── routers/
│   │   ├── services/
│   │   └── utils/
│   ├── requirements.txt
│   └── config.py
├── frontend/
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── assets/
├── database/
│   └── init_db.py
├── tests/
├── docs/
├── .gitignore
├── LICENSE
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Node.js 16+ (for frontend development)
- PostgreSQL or SQLite
- Tesseract OCR installed on your system

### Installation

1. Clone the repository:
```bash
git clone https://github.com/bunnyhp/id-scanning-system.git
cd id-scanning-system
```

2. Install backend dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Set up the database:
```bash
python database/init_db.py
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run the backend server:
```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

6. Open the frontend:
```bash
# Simply open frontend/index.html in a browser
# Or use a local server:
cd frontend
python -m http.server 8080
```

## 📋 Configuration

Create a `.env` file in the root directory:

```env
DATABASE_URL=sqlite:///./hotel_security.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ENCRYPTION_KEY=your-encryption-key-32-chars
BLACKLIST_API_URL=https://api.blacklist.example.com
```

## 🔒 Security Features

- **Encrypted Data Storage**: All sensitive information is encrypted at rest
- **Secure API Authentication**: JWT-based authentication
- **Network Security**: HTTPS enforcement, CORS protection
- **Input Validation**: Comprehensive input sanitization
- **Audit Logging**: Complete audit trail of all security events

## 🤖 AI/ML Capabilities

- **OCR Engine**: Tesseract-based text extraction from ID documents
- **Image Processing**: OpenCV for image enhancement and validation
- **Document Validation**: ML-based document authenticity verification
- **Face Recognition**: Optional face matching for enhanced security

## 📊 API Documentation

Once the server is running, visit:
- API Docs: `http://localhost:8000/docs`
- Alternative Docs: `http://localhost:8000/redoc`

## 🧪 Testing

```bash
pytest tests/
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**bunnyhp**
- GitHub: [@bunnyhp](https://github.com/bunnyhp)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/bunnyhp/id-scanning-system/issues).

## 🙏 Acknowledgments

- Developed for a hotel
- Built with FastAPI, OpenCV, Tesseract OCR
- Open-source community contributions welcome

---

**Note**: This system is designed for hotel security purposes. Ensure compliance with local privacy and data protection regulations.

