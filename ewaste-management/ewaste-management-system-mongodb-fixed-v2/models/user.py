from database import db, BaseModel
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from bson.objectid import ObjectId

class User(BaseModel):
    """User model for MongoDB"""
    collection = 'users'
    
    @staticmethod
    def create(name, email, password, phone, address=None):
        """Create a new user"""
        user_data = {
            'name': name,
            'email': email.lower(),
            'password_hash': generate_password_hash(password),
            'phone': phone,
            'address': address,
            'is_verified': False,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        user_id = db.users.insert_one(user_data).inserted_id
        user_data['_id'] = user_id
        return user_data
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        return db.users.find_one({'email': email.lower()})
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        return db.users.find_one({'_id': user_id})
    
    @staticmethod
    def check_password(user, password):
        """Check if password is correct"""
        return check_password_hash(user['password_hash'], password)
    
    @staticmethod
    def update(user_id, update_data):
        """Update user"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        update_data['updated_at'] = datetime.utcnow()
        return db.users.update_one(
            {'_id': user_id},
            {'$set': update_data}
        )
    
    @staticmethod
    def verify_user(user_id):
        """Mark user as verified"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        return db.users.update_one(
            {'_id': user_id},
            {'$set': {'is_verified': True, 'updated_at': datetime.utcnow()}}
        )
    
    @staticmethod
    def get_all_users():
        """Get all users"""
        return list(db.users.find().sort('created_at', -1))
    
    @staticmethod
    def count_users():
        """Count total users"""
        return db.users.count_documents({})


class OTPVerification(BaseModel):
    """OTP Verification model for MongoDB"""
    collection = 'otp_verification'
    
    @staticmethod
    def create(user_id, otp, expires_at):
        """Create OTP record"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        otp_data = {
            'user_id': user_id,
            'otp': otp,
            'expires_at': expires_at,
            'is_used': False,
            'created_at': datetime.utcnow()
        }
        return db.otp_verification.insert_one(otp_data).inserted_id
    
    @staticmethod
    def find_valid_otp(user_id, otp):
        """Find valid OTP for user"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        return db.otp_verification.find_one({
            'user_id': user_id,
            'otp': otp,
            'is_used': False,
            'expires_at': {'$gt': datetime.utcnow()}
        })
    
    @staticmethod
    def mark_as_used(otp_id):
        """Mark OTP as used"""
        if isinstance(otp_id, str):
            otp_id = ObjectId(otp_id)
        
        return db.otp_verification.update_one(
            {'_id': otp_id},
            {'$set': {'is_used': True}}
        )
    
    @staticmethod
    def delete_user_otps(user_id):
        """Delete all OTPs for a user"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        return db.otp_verification.delete_many({'user_id': user_id})
