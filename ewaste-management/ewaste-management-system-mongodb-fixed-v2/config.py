import os
from datetime import timedelta

class Config:
    # Secret key for session management
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'ewaste-secret-key-2024-secure'
    
    # MongoDB configuration
    MONGODB_URI = os.environ.get('MONGODB_URI') or 'mongodb://localhost:27017/ewaste_db'
    MONGODB_DB_NAME = 'ewaste_db'
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Mail configuration for OTP
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME') or 'aishwaryagk652@gmail.com'
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD') or 'jnpa nsox gqrg mnvi'
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_USERNAME') or 'aishwaryagk652@gmail.com'
    
    # OTP configuration
    OTP_EXPIRY_MINUTES = 10
    
    # Upload configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = 'static/uploads'
    
    # Pagination
    BOOKINGS_PER_PAGE = 10
    
    # Admin credentials (default)
    DEFAULT_ADMIN_EMAIL = 'admin@ewaste.com'
    DEFAULT_ADMIN_PASSWORD = 'admin123'
