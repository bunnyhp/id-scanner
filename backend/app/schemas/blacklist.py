"""
Blacklist schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BlacklistEntryCreate(BaseModel):
    """Blacklist entry creation schema"""
    guest_id: int
    reason: str
    source: str = "manual"
    severity: str = "medium"
    is_active: bool = True


class BlacklistEntryResponse(BaseModel):
    """Blacklist entry response schema"""
    id: int
    guest_id: int
    reason: str
    source: str
    severity: str
    added_by: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

