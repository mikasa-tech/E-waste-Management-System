"""
Test MongoDB connection
Run this to verify MongoDB is working correctly
"""

from pymongo import MongoClient
from config import Config

def test_connection():
    print("Testing MongoDB Connection...")
    print(f"URI: {Config.MONGODB_URI}")
    print(f"Database: {Config.MONGODB_DB_NAME}")
    
    try:
        # Connect to MongoDB
        client = MongoClient(Config.MONGODB_URI, serverSelectionTimeoutMS=5000)
        
        # Test the connection
        client.admin.command('ping')
        print("✅ MongoDB connection successful!")
        
        # Get database
        db = client[Config.MONGODB_DB_NAME]
        
        # List collections
        collections = db.list_collection_names()
        print(f"\n📚 Collections in '{Config.MONGODB_DB_NAME}':")
        if collections:
            for collection in collections:
                count = db[collection].count_documents({})
                print(f"  - {collection}: {count} documents")
        else:
            print("  No collections yet (database not initialized)")
        
        # Get MongoDB version
        server_info = client.server_info()
        print(f"\n🔧 MongoDB Version: {server_info['version']}")
        
        client.close()
        return True
        
    except Exception as e:
        print(f"❌ MongoDB connection failed: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Make sure MongoDB is running:")
        print("   - Linux: sudo systemctl status mongodb")
        print("   - macOS: brew services list")
        print("   - Windows: Check Services app")
        print("\n2. Start MongoDB:")
        print("   - Linux: sudo systemctl start mongodb")
        print("   - macOS: brew services start mongodb-community")
        print("   - Windows: net start MongoDB")
        print("\n3. Check connection URI in config.py")
        return False

if __name__ == '__main__':
    test_connection()
