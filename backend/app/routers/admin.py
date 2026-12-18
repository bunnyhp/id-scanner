"""
Admin router
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.user import User
from app.models.guest import Guest, IDScan, SecurityEvent
from app.services.auth_service import AuthService

router = APIRouter()


def require_superuser(current_user: User = Depends(AuthService.get_current_active_user)) -> User:
    """Require superuser privileges"""
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Superuser privileges required"
        )
    return current_user


@router.get("/admin/stats")
async def get_statistics(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_superuser)
):
    """Get system statistics"""
    total_guests = db.query(Guest).count()
    blacklisted_guests = db.query(Guest).filter(Guest.is_blacklisted == True).count()
    total_scans = db.query(IDScan).count()
    approved_scans = db.query(IDScan).filter(IDScan.verification_status == "approved").count()
    rejected_scans = db.query(IDScan).filter(IDScan.verification_status == "rejected").count()
    total_events = db.query(SecurityEvent).count()
    
    return {
        "total_guests": total_guests,
        "blacklisted_guests": blacklisted_guests,
        "total_scans": total_scans,
        "approved_scans": approved_scans,
        "rejected_scans": rejected_scans,
        "total_security_events": total_events
    }


@router.get("/admin/security-events")
async def get_security_events(
    skip: int = 0,
    limit: int = 100,
    severity: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_superuser)
):
    """Get security events"""
    query = db.query(SecurityEvent)
    if severity:
        query = query.filter(SecurityEvent.severity == severity)
    events = query.order_by(SecurityEvent.created_at.desc()).offset(skip).limit(limit).all()
    return events

