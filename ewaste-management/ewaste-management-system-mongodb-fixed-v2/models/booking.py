from database import db, BaseModel
from datetime import datetime
from bson.objectid import ObjectId

class Booking(BaseModel):
    """Booking model for MongoDB"""
    collection = 'bookings'
    
    @staticmethod
    def create(user_id, location_id, waste_type, pickup_address, 
               preferred_date, preferred_time, contact_number,
               waste_description=None, quantity_estimate=None, 
               special_instructions=None):
        """Create a new booking"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        if isinstance(location_id, str):
            location_id = ObjectId(location_id)
        
        booking_data = {
            'user_id': user_id,
            'location_id': location_id,
            'waste_type': waste_type,
            'waste_description': waste_description,
            'quantity_estimate': quantity_estimate,
            'pickup_address': pickup_address,
            'preferred_date': preferred_date,
            'preferred_time': preferred_time,
            'contact_number': contact_number,
            'status': 'pending',
            'special_instructions': special_instructions,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        booking_id = db.bookings.insert_one(booking_data).inserted_id
        booking_data['_id'] = booking_id
        return booking_data
    
    @staticmethod
    def find_by_id(booking_id):
        """Find booking by ID"""
        if isinstance(booking_id, str):
            booking_id = ObjectId(booking_id)
        return db.bookings.find_one({'_id': booking_id})
    
    @staticmethod
    def find_by_user(user_id, limit=None, skip=None):
        """Find bookings by user"""
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        query = db.bookings.find({'user_id': user_id}).sort('created_at', -1)
        
        if skip:
            query = query.skip(skip)
        if limit:
            query = query.limit(limit)
        
        return list(query)
    
    @staticmethod
    def get_all(status=None, limit=None, skip=None):
        """Get all bookings with optional status filter"""
        query = {}
        if status:
            query['status'] = status
        
        cursor = db.bookings.find(query).sort('created_at', -1)
        
        if skip:
            cursor = cursor.skip(skip)
        if limit:
            cursor = cursor.limit(limit)
        
        return list(cursor)
    
    @staticmethod
    def update_status(booking_id, status):
        """Update booking status"""
        if isinstance(booking_id, str):
            booking_id = ObjectId(booking_id)
        
        return db.bookings.update_one(
            {'_id': booking_id},
            {'$set': {'status': status, 'updated_at': datetime.utcnow()}}
        )
    
    @staticmethod
    def update(booking_id, update_data):
        """Update booking"""
        if isinstance(booking_id, str):
            booking_id = ObjectId(booking_id)
        
        update_data['updated_at'] = datetime.utcnow()
        return db.bookings.update_one(
            {'_id': booking_id},
            {'$set': update_data}
        )
    
    @staticmethod
    def delete(booking_id):
        """Delete booking"""
        if isinstance(booking_id, str):
            booking_id = ObjectId(booking_id)
        
        return db.bookings.delete_one({'_id': booking_id})
    
    @staticmethod
    def count_bookings(status=None, user_id=None):
        """Count bookings with optional filters"""
        query = {}
        if status:
            query['status'] = status
        if user_id:
            if isinstance(user_id, str):
                user_id = ObjectId(user_id)
            query['user_id'] = user_id
        
        return db.bookings.count_documents(query)
    
    @staticmethod
    def count_by_status():
        """Count bookings grouped by status"""
        pipeline = [
            {'$group': {
                '_id': '$status',
                'count': {'$sum': 1}
            }}
        ]
        results = list(db.bookings.aggregate(pipeline))
        return {item['_id']: item['count'] for item in results}
    
    @staticmethod
    def to_dict(booking, include_user=True, include_location=True):
        """Convert booking document to dictionary with related data"""
        if not booking:
            return None
        
        result = {
            'id': str(booking['_id']),
            'waste_type': booking.get('waste_type'),
            'waste_description': booking.get('waste_description'),
            'quantity_estimate': booking.get('quantity_estimate'),
            'pickup_address': booking.get('pickup_address'),
            'preferred_date': booking.get('preferred_date').strftime('%Y-%m-%d') if booking.get('preferred_date') else None,
            'preferred_time': booking.get('preferred_time'),
            'contact_number': booking.get('contact_number'),
            'status': booking.get('status'),
            'special_instructions': booking.get('special_instructions'),
            'created_at': booking.get('created_at').strftime('%Y-%m-%d %H:%M:%S') if booking.get('created_at') else None
        }
        
        # Include user information if requested
        if include_user:
            from models.user import User
            user = User.find_by_id(booking['user_id'])
            if user:
                result['user_name'] = user.get('name')
                result['user_email'] = user.get('email')
                result['user_id'] = str(user['_id'])
        
        # Include location information if requested
        if include_location:
            from models.location import Location
            location = Location.find_by_id(booking['location_id'])
            if location:
                result['location_name'] = location.get('name')
                result['location_city'] = location.get('city')
                result['location_id'] = str(location['_id'])
        
        return result
