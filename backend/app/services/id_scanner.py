"""
AI-powered ID scanning service
"""
import cv2
import pytesseract
import numpy as np
from PIL import Image
from typing import Dict, Any, Optional, Tuple
import re
import logging
from pathlib import Path

from config import settings

logger = logging.getLogger(__name__)


class IDScanner:
    """AI-driven ID document scanning and OCR service"""
    
    def __init__(self):
        """Initialize the ID scanner"""
        if settings.TESSERACT_CMD:
            pytesseract.pytesseract.tesseract_cmd = settings.TESSERACT_CMD
    
    def preprocess_image(self, image_path: str) -> np.ndarray:
        """Preprocess image for better OCR results"""
        try:
            # Read image
            img = cv2.imread(image_path)
            if img is None:
                raise ValueError(f"Could not read image: {image_path}")
            
            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Apply denoising
            denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
            
            # Apply thresholding
            _, thresh = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # Apply morphological operations
            kernel = np.ones((1, 1), np.uint8)
            processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
            
            return processed
        except Exception as e:
            logger.error(f"Error preprocessing image: {e}")
            # Return original if preprocessing fails
            return cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    def extract_text(self, image_path: str) -> str:
        """Extract text from ID image using OCR"""
        try:
            # Preprocess image
            processed_img = self.preprocess_image(image_path)
            
            # Perform OCR
            custom_config = r'--oem 3 --psm 6'
            text = pytesseract.image_to_string(
                processed_img,
                lang=settings.OCR_LANGUAGES,
                config=custom_config
            )
            
            return text.strip()
        except Exception as e:
            logger.error(f"Error extracting text: {e}")
            return ""
    
    def extract_fields(self, image_path: str) -> Dict[str, Any]:
        """Extract structured fields from ID document"""
        try:
            text = self.extract_text(image_path)
            
            # Extract common ID fields using regex patterns
            fields = {
                "raw_text": text,
                "name": self._extract_name(text),
                "id_number": self._extract_id_number(text),
                "date_of_birth": self._extract_date_of_birth(text),
                "nationality": self._extract_nationality(text),
                "address": self._extract_address(text),
                "expiry_date": self._extract_expiry_date(text),
            }
            
            # Calculate confidence score
            confidence = self._calculate_confidence(fields)
            fields["confidence"] = confidence
            
            return fields
        except Exception as e:
            logger.error(f"Error extracting fields: {e}")
            return {"raw_text": "", "confidence": 0.0}
    
    def _extract_name(self, text: str) -> Optional[str]:
        """Extract name from text"""
        # Look for common name patterns
        patterns = [
            r'Name[:\s]+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)',
            r'Full Name[:\s]+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)',
            r'([A-Z][a-z]+\s+[A-Z][a-z]+)',  # Simple two-word name
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_id_number(self, text: str) -> Optional[str]:
        """Extract ID number from text"""
        patterns = [
            r'ID[#:\s]+([A-Z0-9]{6,20})',
            r'Passport[#:\s]+([A-Z0-9]{6,20})',
            r'([A-Z]{1,2}[0-9]{6,12})',  # Common ID format
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_date_of_birth(self, text: str) -> Optional[str]:
        """Extract date of birth from text"""
        patterns = [
            r'DOB[:\s]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'Date of Birth[:\s]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        ]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_nationality(self, text: str) -> Optional[str]:
        """Extract nationality from text"""
        patterns = [
            r'Nationality[:\s]+([A-Z][a-z]+)',
            r'Country[:\s]+([A-Z][a-z]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_address(self, text: str) -> Optional[str]:
        """Extract address from text"""
        patterns = [
            r'Address[:\s]+([A-Z0-9\s,]+)',
            r'Residence[:\s]+([A-Z0-9\s,]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()[:200]  # Limit length
        return None
    
    def _extract_expiry_date(self, text: str) -> Optional[str]:
        """Extract expiry date from text"""
        patterns = [
            r'Expiry[:\s]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'Exp[:\s]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _calculate_confidence(self, fields: Dict[str, Any]) -> float:
        """Calculate confidence score based on extracted fields"""
        required_fields = ["name", "id_number"]
        found_fields = sum(1 for field in required_fields if fields.get(field))
        base_score = found_fields / len(required_fields) * 0.7
        
        # Bonus for additional fields
        additional_fields = ["date_of_birth", "nationality", "address"]
        additional_score = sum(0.1 for field in additional_fields if fields.get(field))
        
        return min(1.0, base_score + additional_score)
    
    def validate_document(self, image_path: str) -> Tuple[bool, list]:
        """Validate document authenticity and quality"""
        flags = []
        
        try:
            img = cv2.imread(image_path)
            if img is None:
                flags.append("invalid_image")
                return False, flags
            
            # Check image quality
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            if laplacian_var < 100:
                flags.append("low_quality")
            
            # Check image dimensions
            height, width = img.shape[:2]
            if width < 200 or height < 200:
                flags.append("small_dimensions")
            
            # Check for basic document structure
            text = self.extract_text(image_path)
            if len(text) < 20:
                flags.append("insufficient_text")
            
            is_valid = len(flags) == 0
            return is_valid, flags
            
        except Exception as e:
            logger.error(f"Error validating document: {e}")
            flags.append("validation_error")
            return False, flags

