"""
Initialize database with tables and default admin user
"""
import sys
from pathlib import Path
import os

# Add backend directory to path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))
os.chdir(backend_path)

from app.database import engine, Base, SessionLocal
from app.models.user import User
from app.models.guest import Guest, IDScan, BlacklistEntry, SecurityEvent
from app.services.auth_service import AuthService
from sqlalchemy.orm import Session


def init_db():
    """Initialize database"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")
    
    # Create default admin user
    db = SessionLocal()
    try:
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            print("Creating default admin user...")
            admin_user = User(
                username="admin",
                email="admin@example.com",
                hashed_password=AuthService.get_password_hash("admin123"),
                full_name="System Administrator",
                is_superuser=True,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("Default admin user created!")
            print("Username: admin")
            print("Password: admin123")
            print("⚠️  Please change the default password after first login!")
        else:
            print("Admin user already exists.")
    except Exception as e:
        print(f"Error creating admin user: {e}")
        db.rollback()
    finally:
        db.close()
    
    print("Database initialization complete!")


if __name__ == "__main__":
    init_db()

