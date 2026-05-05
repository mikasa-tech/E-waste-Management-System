from database import db, BaseModel
from datetime import datetime
from bson.objectid import ObjectId

class Location(BaseModel):
    """Location model for MongoDB"""
    collection = 'locations'
    
    @staticmethod
    def create(name, city, address, contact_number, email=None, 
               accepted_waste_types=None, operating_hours=None):
        """Create a new location"""
        location_data = {
            'name': name,
            'city': city,
            'address': address,
            'contact_number': contact_number,
            'email': email,
            'accepted_waste_types': accepted_waste_types,
            'operating_hours': operating_hours,
            'is_active': True,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        location_id = db.locations.insert_one(location_data).inserted_id
        location_data['_id'] = location_id
        return location_data
    
    @staticmethod
    def find_by_id(location_id):
        """Find location by ID"""
        if isinstance(location_id, str):
            location_id = ObjectId(location_id)
        return db.locations.find_one({'_id': location_id})
    
    @staticmethod
    def find_by_city(city):
        """Find locations by city"""
        return list(db.locations.find({'city': city, 'is_active': True}))
    
    @staticmethod
    def get_all_active():
        """Get all active locations"""
        return list(db.locations.find({'is_active': True}).sort('city', 1))
    
    @staticmethod
    def get_all():
        """Get all locations"""
        return list(db.locations.find().sort('created_at', -1))
    
    @staticmethod
    def update(location_id, update_data):
        """Update location"""
        if isinstance(location_id, str):
            location_id = ObjectId(location_id)
        
        update_data['updated_at'] = datetime.utcnow()
        return db.locations.update_one(
            {'_id': location_id},
            {'$set': update_data}
        )
    
    @staticmethod
    def delete(location_id):
        """Delete location (soft delete by marking inactive)"""
        if isinstance(location_id, str):
            location_id = ObjectId(location_id)
        
        return db.locations.update_one(
            {'_id': location_id},
            {'$set': {'is_active': False, 'updated_at': datetime.utcnow()}}
        )
    
    @staticmethod
    def count_locations():
        """Count total locations"""
        return db.locations.count_documents({'is_active': True})
    
    @staticmethod
    def to_dict(location):
        """Convert location document to dictionary"""
        if location:
            return {
                'id': str(location['_id']),
                'name': location.get('name'),
                'city': location.get('city'),
                'address': location.get('address'),
                'contact_number': location.get('contact_number'),
                'email': location.get('email'),
                'accepted_waste_types': location.get('accepted_waste_types'),
                'operating_hours': location.get('operating_hours'),
                'is_active': location.get('is_active', True)
            }
        return None
