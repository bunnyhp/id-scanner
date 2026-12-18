"""
Blacklist verification service
"""
import requests
from typing import Optional, Dict, Any
import logging
from sqlalchemy.orm import Session

from app.models.guest import Guest, BlacklistEntry
from config import settings

logger = logging.getLogger(__name__)


class BlacklistService:
    """Service for blacklist verification and management"""
    
    @staticmethod
    def check_blacklist(db: Session, guest_id: int) -> Optional[BlacklistEntry]:
        """Check if guest is in local blacklist"""
        return db.query(BlacklistEntry).filter(
            BlacklistEntry.guest_id == guest_id,
            BlacklistEntry.is_active == True
        ).first()
    
    @staticmethod
    def check_external_blacklist(id_number: str, name: str) -> Dict[str, Any]:
        """Check external blacklist API if configured"""
        if not settings.BLACKLIST_API_URL or not settings.ENABLE_BLACKLIST_CHECK:
            return {"checked": False, "blacklisted": False}
        
        try:
            headers = {}
            if settings.BLACKLIST_API_KEY:
                headers["Authorization"] = f"Bearer {settings.BLACKLIST_API_KEY}"
            
            payload = {
                "id_number": id_number,
                "name": name
            }
            
            response = requests.post(
                settings.BLACKLIST_API_URL,
                json=payload,
                headers=headers,
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "checked": True,
                    "blacklisted": data.get("blacklisted", False),
                    "reason": data.get("reason"),
                    "severity": data.get("severity", "medium")
                }
            else:
                logger.warning(f"Blacklist API returned status {response.status_code}")
                return {"checked": False, "blacklisted": False}
                
        except Exception as e:
            logger.error(f"Error checking external blacklist: {e}")
            return {"checked": False, "blacklisted": False, "error": str(e)}
    
    @staticmethod
    def add_to_blacklist(
        db: Session,
        guest_id: int,
        reason: str,
        source: str = "manual",
        severity: str = "medium",
        added_by: Optional[str] = None
    ) -> BlacklistEntry:
        """Add guest to blacklist"""
        # Check if entry already exists
        existing = db.query(BlacklistEntry).filter(
            BlacklistEntry.guest_id == guest_id
        ).first()
        
        if existing:
            existing.reason = reason
            existing.severity = severity
            existing.is_active = True
            existing.source = source
            if added_by:
                existing.added_by = added_by
            db.commit()
            db.refresh(existing)
            return existing
        
        # Create new entry
        entry = BlacklistEntry(
            guest_id=guest_id,
            reason=reason,
            source=source,
            severity=severity,
            added_by=added_by,
            is_active=True
        )
        db.add(entry)
        
        # Update guest record
        guest = db.query(Guest).filter(Guest.id == guest_id).first()
        if guest:
            guest.is_blacklisted = True
            guest.blacklist_reason = reason
        
        db.commit()
        db.refresh(entry)
        return entry
    
    @staticmethod
    def remove_from_blacklist(db: Session, guest_id: int) -> bool:
        """Remove guest from blacklist"""
        entry = db.query(BlacklistEntry).filter(
            BlacklistEntry.guest_id == guest_id
        ).first()
        
        if entry:
            entry.is_active = False
            
            # Update guest record
            guest = db.query(Guest).filter(Guest.id == guest_id).first()
            if guest:
                guest.is_blacklisted = False
                guest.blacklist_reason = None
            
            db.commit()
            return True
        return False

