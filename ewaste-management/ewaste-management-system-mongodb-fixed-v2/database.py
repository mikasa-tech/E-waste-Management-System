from pymongo import MongoClient, ASCENDING, DESCENDING
from config import Config
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from bson.objectid import ObjectId

# MongoDB client - will be initialized by init_db
_client = None
_db = None

def init_db(app):
    """Initialize MongoDB connection"""
    global _client, _db
    try:
        _client = MongoClient(app.config['MONGODB_URI'], serverSelectionTimeoutMS=5000)
        _db = _client[app.config['MONGODB_DB_NAME']]
        
        # Test the connection
        print(f"[OK] Successfully connected to MongoDB database: {app.config['MONGODB_DB_NAME']}")
        
        # Create indexes for better performance
        create_indexes()
        
        return _db
    except Exception as e:
        print(f"[ERROR] Failed to connect to MongoDB: {str(e)}")
        print(f"  URI: {app.config['MONGODB_URI']}")
        print(f"\nPlease ensure:")
        print("  1. MongoDB is installed and running")
        print("  2. MongoDB service is started (mongod)")
        print("  3. The connection URI is correct")
        raise

def get_db():
    """Get database instance"""
    if _db is None:
        raise RuntimeError("Database not initialized. Call init_db(app) first.")
    return _db

# Convenience property for accessing db
class DatabaseProxy:
    """Proxy object to access database collections"""
    def __getattr__(self, name):
        db_instance = get_db()
        if db_instance is None:
            raise RuntimeError(f"Cannot access collection '{name}': Database not initialized")
        return getattr(db_instance, name)

db = DatabaseProxy()

def create_indexes():
    """Create database indexes"""
    try:
        database = get_db()
        
        # Users collection
        try:
            database.users.create_index([('email', ASCENDING)], unique=True)
        except:
            pass  # Index might already exist
        database.users.create_index([('created_at', DESCENDING)])
        
        # Admins collection
        try:
            database.admins.create_index([('email', ASCENDING)], unique=True)
            database.admins.create_index([('username', ASCENDING)], unique=True)
        except:
            pass
        
        # Locations collection
        database.locations.create_index([('city', ASCENDING)])
        database.locations.create_index([('is_active', ASCENDING)])
        
        # Bookings collection
        database.bookings.create_index([('user_id', ASCENDING)])
        database.bookings.create_index([('status', ASCENDING)])
        database.bookings.create_index([('created_at', DESCENDING)])
        database.bookings.create_index([('preferred_date', ASCENDING)])
        
        # OTP Verification collection
        database.otp_verification.create_index([('user_id', ASCENDING)])
        database.otp_verification.create_index([('expires_at', ASCENDING)])
        
        print("[OK] Database indexes created successfully")
    except Exception as e:
        print(f"[ERROR] Failed to create indexes: {str(e)}")

# Helper functions for database operations
class BaseModel:
    """Base model with common methods"""
    
    @classmethod
    def find_by_id(cls, collection_name, doc_id):
        """Find document by ID"""
        if isinstance(doc_id, str):
            doc_id = ObjectId(doc_id)
        return db[collection_name].find_one({'_id': doc_id})
    
    @classmethod
    def find_one(cls, collection_name, query):
        """Find one document"""
        return db[collection_name].find_one(query)
    
    @classmethod
    def find_all(cls, collection_name, query=None, sort=None, limit=None, skip=None):
        """Find all documents matching query"""
        query = query or {}
        cursor = db[collection_name].find(query)
        
        if sort:
            cursor = cursor.sort(sort)
        if skip:
            cursor = cursor.skip(skip)
        if limit:
            cursor = cursor.limit(limit)
            
        return list(cursor)
    
    @classmethod
    def insert_one(cls, collection_name, document):
        """Insert a document"""
        if 'created_at' not in document:
            document['created_at'] = datetime.utcnow()
        document['updated_at'] = datetime.utcnow()
        result = db[collection_name].insert_one(document)
        return result.inserted_id
    
    @classmethod
    def update_one(cls, collection_name, query, update):
        """Update a document"""
        if '$set' not in update:
            update = {'$set': update}
        update['$set']['updated_at'] = datetime.utcnow()
        return db[collection_name].update_one(query, update)
    
    @classmethod
    def delete_one(cls, collection_name, query):
        """Delete a document"""
        return db[collection_name].delete_one(query)
    
    @classmethod
    def count(cls, collection_name, query=None):
        """Count documents"""
        query = query or {}
        return db[collection_name].count_documents(query)
