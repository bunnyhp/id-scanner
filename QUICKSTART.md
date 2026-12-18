# Quick Start Guide

Get the ID Scanning System up and running in 5 minutes!

## Step 1: Install Tesseract OCR

**Windows:**
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install and add to PATH

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

## Step 2: Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

## Step 3: Initialize Database

```bash
python database/init_db.py
```

This creates:
- Database tables
- Default admin user (username: `admin`, password: `admin123`)

## Step 4: Start the Server

```bash
cd backend
python run.py
```

Server runs at: `http://localhost:8000`

## Step 5: Open Frontend

Open `frontend/index.html` in your web browser, or:

```bash
cd frontend
python -m http.server 8080
```

Then visit: `http://localhost:8080`

## Step 6: Login

- Username: `admin`
- Password: `admin123`

**⚠️ Change the password immediately!**

## That's It! 🎉

You can now:
- Scan ID documents
- Manage guests
- Check blacklists
- View security events
- Access admin dashboard

## Troubleshooting

**Tesseract not found?**
- Make sure Tesseract is installed and in your PATH
- Or set `TESSERACT_CMD` in `.env` file

**Port 8000 already in use?**
- Change port in `backend/run.py`
- Update `API_BASE_URL` in `frontend/js/app.js`

**Database errors?**
- Ensure you have write permissions
- Check database path in `.env`

## Next Steps

1. Configure `.env` file for production
2. Change default admin password
3. Set up external blacklist API (optional)
4. Review security settings
5. Test ID scanning with sample documents

For detailed documentation, see [docs/SETUP.md](docs/SETUP.md)

