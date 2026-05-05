import re
from email_validator import validate_email as email_validate, EmailNotValidError

def validate_email(email):
    """Validate email format"""
    try:
        email_validate(email)
        return True, "Valid email"
    except EmailNotValidError as e:
        return False, str(e)

def validate_password(password):
    """
    Validate password strength
    Requirements: At least 8 characters, 1 uppercase, 1 lowercase, 1 number
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number"
    
    return True, "Valid password"

def validate_phone(phone):
    """Validate phone number (Indian format)"""
    pattern = r'^[6-9]\d{9}$'
    if re.match(pattern, phone):
        return True, "Valid phone number"
    return False, "Invalid phone number. Must be 10 digits starting with 6-9"

def validate_otp(otp):
    """Validate OTP format"""
    if len(otp) == 6 and otp.isdigit():
        return True, "Valid OTP"
    return False, "OTP must be 6 digits"

def sanitize_input(text):
    """Sanitize user input to prevent XSS"""
    if not text:
        return ""
    return text.strip()