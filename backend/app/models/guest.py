"""
Guest and ID scanning models
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, JSON, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class Guest(Base):
    """Guest information model"""
    __tablename__ = "guests"
    
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False, index=True)
    last_name = Column(String, nullable=False, index=True)
    date_of_birth = Column(String, nullable=True)
    id_number = Column(String, unique=True, index=True, nullable=False)
    id_type = Column(String, nullable=False)  # passport, driver_license, national_id
    nationality = Column(String, nullable=True)
    address = Column(Text, nullable=True)
    phone = Column(String, nullable=True)
    email = Column(String, nullable=True)
    is_blacklisted = Column(Boolean, default=False)
    blacklist_reason = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    scans = relationship("IDScan", back_populates="guest")
    blacklist_entry = relationship("BlacklistEntry", back_populates="guest", uselist=False)


class IDScan(Base):
    """ID scan record model"""
    __tablename__ = "id_scans"
    
    id = Column(Integer, primary_key=True, index=True)
    guest_id = Column(Integer, ForeignKey("guests.id"), nullable=False)
    scan_type = Column(String, nullable=False)  # check_in, verification, etc.
    image_path = Column(String, nullable=False)
    ocr_data = Column(JSON, nullable=True)  # Extracted text data
    verification_status = Column(String, nullable=False)  # approved, rejected, pending
    verification_score = Column(Float, nullable=True)  # Confidence score
    is_valid_document = Column(Boolean, default=True)
    security_flags = Column(JSON, nullable=True)  # List of security concerns
    scanned_by = Column(String, nullable=True)  # User who performed scan
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    guest = relationship("Guest", back_populates="scans")


class BlacklistEntry(Base):
    """Blacklist entry model"""
    __tablename__ = "blacklist_entries"
    
    id = Column(Integer, primary_key=True, index=True)
    guest_id = Column(Integer, ForeignKey("guests.id"), nullable=False, unique=True)
    reason = Column(Text, nullable=False)
    source = Column(String, nullable=False)  # manual, api, import
    severity = Column(String, nullable=False)  # low, medium, high, critical
    added_by = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    guest = relationship("Guest", back_populates="blacklist_entry")


class SecurityEvent(Base):
    """Security event log model"""
    __tablename__ = "security_events"
    
    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, nullable=False, index=True)  # scan, blacklist_match, access_denied, etc.
    guest_id = Column(Integer, ForeignKey("guests.id"), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    description = Column(Text, nullable=False)
    severity = Column(String, nullable=False)  # info, warning, error, critical
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)

