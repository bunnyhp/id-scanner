"""
Security router
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.services.auth_service import AuthService
from app.services.security_service import SecurityService

router = APIRouter()


@router.get("/security/events")
async def get_recent_security_events(
    limit: int = 50,
    event_type: str = None,
    severity: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Get recent security events"""
    events = SecurityService.get_recent_events(db, limit, event_type, severity)
    return events

