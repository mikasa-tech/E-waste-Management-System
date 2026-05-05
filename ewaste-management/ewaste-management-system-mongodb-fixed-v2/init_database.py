"""
MongoDB Database Initialization Script
Run this from the project root directory: python init_database.py
"""

from app import create_app
from database import db
from models.admin import Admin
from models.location import Location

def init_database():
    """Initialize the database with default data"""
    app = create_app()
    with app.app_context():
        print("--- Initializing MongoDB database ---")
        
        # Create default admin if not exists
        admin = Admin.find_by_email('admin@ewaste.com')
        if not admin:
            admin = Admin.create(
                username='admin',
                email='admin@ewaste.com',
                password='admin123'
            )
            print("[OK] Default admin created (email: admin@ewaste.com, password: admin123)")
        else:
            # Force update password to admin123
            from werkzeug.security import generate_password_hash
            db.admins.update_one(
                {'_id': admin['_id']},
                {'$set': {'password_hash': generate_password_hash('admin123')}}
            )
            print("[OK] Admin password reset/verified (email: admin@ewaste.com, password: admin123)")
        
        # Add sample locations if none exist
        if Location.count_locations() == 0:
            print("--- Adding sample locations ---")
            locations_data = [
                {
                    'name': "Green E-Waste Recycling Center",
                    'city': "Bangalore",
                    'address': "123 MG Road, Bangalore, Karnataka 560001",
                    'contact_number': "9876543210",
                    'email': "bangalore@ewaste.com",
                    'accepted_waste_types': "Computers, Laptops, Mobile Phones, Tablets, Printers, TVs, Monitors",
                    'operating_hours': "Mon-Sat: 9:00 AM - 6:00 PM"
                },
                {
                    'name': "Eco-Friendly E-Waste Hub",
                    'city': "Bangalore",
                    'address': "456 Koramangala, Bangalore, Karnataka 560034",
                    'contact_number': "9876543211",
                    'email': "koramangala@ewaste.com",
                    'accepted_waste_types': "Mobile Phones, Laptops, Chargers, Batteries, Small Electronics",
                    'operating_hours': "Mon-Sat: 10:00 AM - 7:00 PM"
                },
                {
                    'name': "Mumbai E-Waste Collection Center",
                    'city': "Mumbai",
                    'address': "789 Andheri West, Mumbai, Maharashtra 400053",
                    'contact_number': "9876543212",
                    'email': "mumbai@ewaste.com",
                    'accepted_waste_types': "All types of Electronic Waste",
                    'operating_hours': "Mon-Fri: 9:00 AM - 5:00 PM"
                },
                {
                    'name': "Delhi Electronic Recycling Hub",
                    'city': "Delhi",
                    'address': "321 Connaught Place, New Delhi, Delhi 110001",
                    'contact_number': "9876543213",
                    'email': "delhi@ewaste.com",
                    'accepted_waste_types': "Computers, Laptops, Mobile Phones, Kitchen Electronics",
                    'operating_hours': "Mon-Sat: 9:00 AM - 6:00 PM"
                },
                {
                    'name': "Hyderabad Green Tech Solutions",
                    'city': "Hyderabad",
                    'address': "555 Hitech City, Hyderabad, Telangana 500081",
                    'contact_number': "9876543214",
                    'email': "hyderabad@ewaste.com",
                    'accepted_waste_types': "IT Equipment, Consumer Electronics, Cables",
                    'operating_hours': "Mon-Sat: 10:00 AM - 7:00 PM"
                },
                {
                    'name': "Chennai E-Waste Management Center",
                    'city': "Chennai",
                    'address': "888 T Nagar, Chennai, Tamil Nadu 600017",
                    'contact_number': "9876543215",
                    'email': "chennai@ewaste.com",
                    'accepted_waste_types': "All Electronics, Home Appliances",
                    'operating_hours': "Mon-Sat: 9:00 AM - 6:00 PM"
                }
            ]
            
            for loc_data in locations_data:
                Location.create(**loc_data)
            
            print(f"[OK] Added {len(locations_data)} sample locations")
        else:
            print(f"[INFO] {Location.count_locations()} locations already exist")
        
        print("\n" + "="*60)
        print("[OK] Database initialization completed successfully!")
        print("="*60)
        print("\nYou can now:")
        print("1. Run the application: python app.py")
        print("2. Access the app at: http://localhost:5000")
        print("3. Admin login at: http://localhost:5000/admin/login")
        print("   Email: admin@ewaste.com")
        print("   Password: admin123")
        print("\n" + "="*60)

if __name__ == '__main__':
    try:
        init_database()
    except Exception as e:
        print(f"\n[ERROR] Error: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Make sure MongoDB is running")
        print("2. Check MongoDB connection in config.py")
        print("3. Default MongoDB URI: mongodb://localhost:27017/ewaste_db")
        print("\nStart MongoDB with:")
        print("   mongod")
