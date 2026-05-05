#!/usr/bin/env python3
"""
Test script to verify MongoDB connection and database setup
"""

import sys
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

def test_mongodb_connection():
    """Test MongoDB connection"""
    print("=" * 60)
    print("E-Waste Management System - MongoDB Connection Test")
    print("=" * 60)
    
    # Connection string
    MONGODB_URI = 'mongodb://localhost:27017/'
    DB_NAME = 'ewaste_db'
    
    print(f"\n1. Testing connection to MongoDB...")
    print(f"   URI: {MONGODB_URI}")
    
    try:
        # Create client with timeout
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
        
        # Test connection
        client.server_info()
        print("   [OK] Successfully connected to MongoDB server")
        
    except ServerSelectionTimeoutError:
        print("   [ERROR] Connection timeout!")
        print("\n   Possible issues:")
        print("   - MongoDB service is not running")
        print("   - MongoDB is not installed")
        print("   - Firewall blocking port 27017")
        print("\n   Solutions:")
        print("   Linux:   sudo systemctl start mongod")
        print("   macOS:   brew services start mongodb-community")
        print("   Windows: net start MongoDB")
        return False
        
    except ConnectionFailure as e:
        print(f"   [ERROR] Connection failed: {e}")
        return False
        
    except Exception as e:
        print(f"   [ERROR] Unexpected error: {e}")
        return False
    
    # Test database access
    print(f"\n2. Testing database access...")
    print(f"   Database: {DB_NAME}")
    
    try:
        db = client[DB_NAME]
        
        # Test write operation
        test_collection = db['test_connection']
        result = test_collection.insert_one({'test': 'data', 'status': 'ok'})
        print(f"   [OK] Write test successful (ID: {result.inserted_id})")
        
        # Test read operation
        doc = test_collection.find_one({'test': 'data'})
        if doc:
            print(f"   [OK] Read test successful")
        
        # Clean up test data
        test_collection.delete_one({'_id': result.inserted_id})
        print(f"   [OK] Cleanup successful")
        
    except Exception as e:
        print(f"   [ERROR] Database operation failed: {e}")
        return False
    
    # List existing collections
    print(f"\n3. Checking existing collections...")
    collections = db.list_collection_names()
    
    if collections:
        print(f"   Found {len(collections)} collection(s):")
        for coll in collections:
            count = db[coll].count_documents({})
            print(f"   - {coll}: {count} document(s)")
    else:
        print("   No collections found (database is empty)")
    
    # Check required collections
    print(f"\n4. Checking required collections...")
    required_collections = ['users', 'admins', 'bookings', 'locations', 'otp_verification']
    
    for coll in required_collections:
        if coll in collections:
            count = db[coll].count_documents({})
            print(f"   [OK] {coll}: {count} document(s)")
        else:
            print(f"   [WARNING] {coll}: Not initialized (will be created on first use)")
    
    # Test indexes
    print(f"\n5. Checking indexes...")
    try:
        if 'users' in collections:
            indexes = list(db.users.list_indexes())
            print(f"   Users collection has {len(indexes)} index(es)")
            for idx in indexes:
                print(f"   - {idx['name']}")
        else:
            print("   [WARNING] Users collection not yet created")
    except Exception as e:
        print(f"   [WARNING] Could not check indexes: {e}")
    
    print("\n" + "=" * 60)
    print("[OK] All tests passed!")
    print("=" * 60)
    print("\nMongoDB is ready for use!")
    print("You can now run the application:")
    print("  python app.py")
    print("=" * 60)
    
    return True

if __name__ == '__main__':
    success = test_mongodb_connection()
    sys.exit(0 if success else 1)
