"""
Security and audit logging service
"""
import logging
from typing import Optional, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.guest import SecurityEvent
from app.database import get_db

logger = logging.getLogger(__name__)


class SecurityService:
    """Service for security event logging and monitoring"""
    
    @staticmethod
    def log_event(
        db: Session,
        event_type: str,
        description: str,
        severity: str = "info",
        guest_id: Optional[int] = None,
        user_id: Optional[int] = None,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> SecurityEvent:
        """Log a security event"""
        event = SecurityEvent(
            event_type=event_type,
            guest_id=guest_id,
            user_id=user_id,
            description=description,
            severity=severity,
            ip_address=ip_address,
            user_agent=user_agent,
            metadata=metadata or {}
        )
        db.add(event)
        db.commit()
        db.refresh(event)
        
        # Also log to application logger
        log_level = getattr(logging, severity.upper(), logging.INFO)
        logger.log(log_level, f"Security Event: {event_type} - {description}")
        
        return event
    
    @staticmethod
    def get_recent_events(
        db: Session,
        limit: int = 100,
        event_type: Optional[str] = None,
        severity: Optional[str] = None
    ):
        """Get recent security events"""
        query = db.query(SecurityEvent)
        
        if event_type:
            query = query.filter(SecurityEvent.event_type == event_type)
        if severity:
            query = query.filter(SecurityEvent.severity == severity)
        
        return query.order_by(SecurityEvent.created_at.desc()).limit(limit).all()

