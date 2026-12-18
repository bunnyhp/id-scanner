"""
ID scanning router
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form, Request
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.models.user import User
from app.models.guest import Guest, IDScan
from app.schemas.scanning import IDScanRequest, IDScanResponse, GuestResponse
from app.services.auth_service import AuthService
from app.services.id_scanner import IDScanner
from app.services.blacklist_service import BlacklistService
from app.services.security_service import SecurityService
from app.utils.file_handler import save_uploaded_file
import json

router = APIRouter()
id_scanner = IDScanner()


@router.post("/scan/upload", response_model=IDScanResponse, status_code=status.HTTP_201_CREATED)
async def scan_id_document(
    request: Request,
    file: UploadFile = File(...),
    scan_type: str = Form("check_in"),
    notes: Optional[str] = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Upload and scan ID document"""
    try:
        # Save uploaded file
        file_path = await save_uploaded_file(file, "id_scans")
        
        # Extract data from ID using OCR
        ocr_data = id_scanner.extract_fields(file_path)
        
        # Validate document
        is_valid, security_flags = id_scanner.validate_document(file_path)
        
        # Determine verification status
        verification_status = "approved"
        if not is_valid:
            verification_status = "rejected"
        elif security_flags:
            verification_status = "pending"
        
        # Check if guest already exists
        id_number = ocr_data.get("id_number")
        guest = None
        
        if id_number:
            guest = db.query(Guest).filter(Guest.id_number == id_number).first()
        
        # Create or update guest
        if not guest:
            guest = Guest(
                first_name=ocr_data.get("name", "").split()[0] if ocr_data.get("name") else "Unknown",
                last_name=" ".join(ocr_data.get("name", "").split()[1:]) if ocr_data.get("name") and len(ocr_data.get("name", "").split()) > 1 else "Unknown",
                date_of_birth=ocr_data.get("date_of_birth"),
                id_number=id_number or "UNKNOWN",
                id_type="national_id",  # Could be determined from image
                nationality=ocr_data.get("nationality"),
                address=ocr_data.get("address")
            )
            db.add(guest)
            db.flush()
        else:
            # Update guest information if needed
            if ocr_data.get("name"):
                name_parts = ocr_data.get("name").split()
                if len(name_parts) > 0:
                    guest.first_name = name_parts[0]
                if len(name_parts) > 1:
                    guest.last_name = " ".join(name_parts[1:])
        
        # Check blacklist
        blacklist_entry = None
        if guest.id:
            blacklist_entry = BlacklistService.check_blacklist(db, guest.id)
            if blacklist_entry:
                guest.is_blacklisted = True
                guest.blacklist_reason = blacklist_entry.reason
                verification_status = "rejected"
                security_flags = security_flags or []
                security_flags.append("blacklisted")
        
        # Check external blacklist if enabled
        if id_number and not blacklist_entry:
            external_check = BlacklistService.check_external_blacklist(
                id_number,
                f"{guest.first_name} {guest.last_name}"
            )
            if external_check.get("blacklisted"):
                BlacklistService.add_to_blacklist(
                    db,
                    guest.id,
                    external_check.get("reason", "External blacklist match"),
                    source="api",
                    severity=external_check.get("severity", "medium")
                )
                verification_status = "rejected"
                security_flags = security_flags or []
                security_flags.append("external_blacklist")
        
        db.commit()
        db.refresh(guest)
        
        # Create scan record
        scan = IDScan(
            guest_id=guest.id,
            scan_type=scan_type,
            image_path=file_path,
            ocr_data=ocr_data,
            verification_status=verification_status,
            verification_score=ocr_data.get("confidence", 0.0),
            is_valid_document=is_valid,
            security_flags=security_flags,
            scanned_by=current_user.username,
            notes=notes
        )
        db.add(scan)
        db.commit()
        db.refresh(scan)
        
        # Log security event
        SecurityService.log_event(
            db,
            event_type="id_scan",
            description=f"ID scanned for guest {guest.id_number} - Status: {verification_status}",
            severity="warning" if verification_status != "approved" else "info",
            guest_id=guest.id,
            user_id=current_user.id,
            ip_address=request.client.host if request.client else None,
            user_agent=request.headers.get("user-agent"),
            metadata={"scan_id": scan.id, "verification_status": verification_status}
        )
        
        # Add guest info to response
        scan_dict = {
            **scan.__dict__,
            "guest": guest
        }
        return IDScanResponse(**scan_dict)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing ID scan: {str(e)}"
        )


@router.get("/scan/{scan_id}", response_model=IDScanResponse)
async def get_scan(
    scan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Get scan details by ID"""
    scan = db.query(IDScan).filter(IDScan.id == scan_id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
    return scan


@router.get("/guests", response_model=list[GuestResponse])
async def list_guests(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """List all guests"""
    guests = db.query(Guest).offset(skip).limit(limit).all()
    return guests


@router.get("/guests/{guest_id}", response_model=GuestResponse)
async def get_guest(
    guest_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_active_user)
):
    """Get guest details"""
    guest = db.query(Guest).filter(Guest.id == guest_id).first()
    if not guest:
        raise HTTPException(status_code=404, detail="Guest not found")
    return guest

