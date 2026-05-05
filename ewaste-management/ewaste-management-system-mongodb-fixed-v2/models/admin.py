from database import db, BaseModel
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from bson.objectid import ObjectId

class Admin(BaseModel):
    """Admin model for MongoDB"""
    collection = 'admins'
    
    @staticmethod
    def create(username, email, password):
        """Create a new admin"""
        admin_data = {
            'username': username,
            'email': email.lower(),
            'password_hash': generate_password_hash(password),
            'created_at': datetime.utcnow(),
            'last_login': None
        }
        admin_id = db.admins.insert_one(admin_data).inserted_id
        admin_data['_id'] = admin_id
        return admin_data
    
    @staticmethod
    def find_by_email(email):
        """Find admin by email"""
        return db.admins.find_one({'email': email.lower()})
    
    @staticmethod
    def find_by_username(username):
        """Find admin by username"""
        return db.admins.find_one({'username': username})
    
    @staticmethod
    def find_by_id(admin_id):
        """Find admin by ID"""
        if isinstance(admin_id, str):
            admin_id = ObjectId(admin_id)
        return db.admins.find_one({'_id': admin_id})
    
    @staticmethod
    def check_password(admin, password):
        """Check if password is correct"""
        return check_password_hash(admin['password_hash'], password)
    
    @staticmethod
    def update_last_login(admin_id):
        """Update last login time"""
        if isinstance(admin_id, str):
            admin_id = ObjectId(admin_id)
        
        return db.admins.update_one(
            {'_id': admin_id},
            {'$set': {'last_login': datetime.utcnow()}}
        )
