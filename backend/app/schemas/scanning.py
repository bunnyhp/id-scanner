"""
ID scanning schemas
"""
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime


class GuestCreate(BaseModel):
    """Guest creation schema"""
    first_name: str
    last_name: str
    date_of_birth: Optional[str] = None
    id_number: str
    id_type: str
    nationality: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class GuestResponse(BaseModel):
    """Guest response schema"""
    id: int
    first_name: str
    last_name: str
    date_of_birth: Optional[str]
    id_number: str
    id_type: str
    nationality: Optional[str]
    address: Optional[str]
    phone: Optional[str]
    email: Optional[str]
    is_blacklisted: bool
    blacklist_reason: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


class IDScanRequest(BaseModel):
    """ID scan request schema"""
    scan_type: str = "check_in"
    notes: Optional[str] = None


class OCRData(BaseModel):
    """OCR extracted data schema"""
    text: str
    fields: Dict[str, Any]
    confidence: float


class IDScanResponse(BaseModel):
    """ID scan response schema"""
    id: int
    guest_id: int
    scan_type: str
    image_path: str
    ocr_data: Optional[Dict[str, Any]]
    verification_status: str
    verification_score: Optional[float]
    is_valid_document: bool
    security_flags: Optional[List[str]]
    scanned_by: Optional[str]
    notes: Optional[str]
    created_at: datetime
    guest: Optional[GuestResponse] = None
    
    class Config:
        from_attributes = True

