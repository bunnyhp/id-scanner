"""
Blacklist management router
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.user import User
from app.models.guest import BlacklistEntry
from app.schemas.blacklist import BlacklistEntryCreate, BlacklistEntryResponse
from app.services.auth_service import AuthService
from app.services.blacklist_service import BlacklistService

router = APIRouter()


@router.post("/blacklist", response_model=BlacklistEntryResponse, status_code=status.HTTP_201_CREATED)
async def add_to_blacklist(
    entry_data: BlacklistEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Add guest to blacklist"""
    entry = BlacklistService.add_to_blacklist(
        db,
        entry_data.guest_id,
        entry_data.reason,
        entry_data.source,
        entry_data.severity,
        current_user.username
    )
    return entry


@router.delete("/blacklist/{guest_id}", status_code=status.HTTP_200_OK)
async def remove_from_blacklist(
    guest_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Remove guest from blacklist"""
    success = BlacklistService.remove_from_blacklist(db, guest_id)
    if not success:
        raise HTTPException(status_code=404, detail="Blacklist entry not found")
    return {"message": "Guest removed from blacklist"}


@router.get("/blacklist", response_model=List[BlacklistEntryResponse])
async def list_blacklist(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """List blacklist entries"""
    query = db.query(BlacklistEntry)
    if active_only:
        query = query.filter(BlacklistEntry.is_active == True)
    entries = query.offset(skip).limit(limit).all()
    return entries


@router.get("/blacklist/{entry_id}", response_model=BlacklistEntryResponse)
async def get_blacklist_entry(
    entry_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Get blacklist entry details"""
    entry = db.query(BlacklistEntry).filter(BlacklistEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Blacklist entry not found")
    return entry

