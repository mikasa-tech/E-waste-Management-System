from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from models.admin import Admin
from models.user import User
from models.booking import Booking
from models.location import Location
from utils.decorators import admin_required
from datetime import datetime, timedelta
from database import get_db

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    if 'admin_id' in session:
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        
        if not email or not password:
            flash('Email and password are required.', 'danger')
            return render_template('admin_login.html')
        
        admin = Admin.find_by_email(email)
        
        if not admin or not Admin.check_password(admin, password):
            flash('Invalid email or password.', 'danger')
            return render_template('admin_login.html')
        
        session['admin_id'] = str(admin['_id'])
        session['admin_username'] = admin['username']
        
        # Update last login
        Admin.update_last_login(admin['_id'])
        
        flash(f'Welcome, {admin["username"]}!', 'success')
        return redirect(url_for('admin.dashboard'))
    
    return render_template('admin_login.html')

@admin_bp.route('/logout')
def admin_logout():
    session.pop('admin_id', None)
    session.pop('admin_username', None)
    flash('Admin logged out successfully.', 'info')
    return redirect(url_for('admin.admin_login'))

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    db = get_db()
    
    # Statistics
    total_users = db.users.count_documents({'is_verified': True})
    total_bookings = db.bookings.count_documents({})
    pending_bookings = db.bookings.count_documents({'status': 'pending'})
    confirmed_bookings = db.bookings.count_documents({'status': 'confirmed'})
    completed_bookings = db.bookings.count_documents({'status': 'completed'})
    cancelled_bookings = db.bookings.count_documents({'status': 'cancelled'})
    total_locations = db.locations.count_documents({'is_active': True})
    
    # Bookings by city - aggregation pipeline
    bookings_by_city_pipeline = [
        {
            '$lookup': {
                'from': 'locations',
                'localField': 'location_id',
                'foreignField': '_id',
                'as': 'location'
            }
        },
        {'$unwind': '$location'},
        {
            '$group': {
                '_id': '$location.city',
                'count': {'$sum': 1}
            }
        },
        {'$sort': {'count': -1}}
    ]
    bookings_by_city = list(db.bookings.aggregate(bookings_by_city_pipeline))
    bookings_by_city_formatted = [(item['_id'], item['count']) for item in bookings_by_city]
    
    # Recent bookings
    recent_bookings_data = Booking.get_all(limit=10)
    recent_bookings = [Booking.to_dict(b) for b in recent_bookings_data]
    
    # Top users (most bookings)
    top_users_pipeline = [
        {
            '$group': {
                '_id': '$user_id',
                'booking_count': {'$sum': 1}
            }
        },
        {'$sort': {'booking_count': -1}},
        {'$limit': 10},
        {
            '$lookup': {
                'from': 'users',
                'localField': '_id',
                'foreignField': '_id',
                'as': 'user'
            }
        },
        {'$unwind': '$user'}
    ]
    top_users_data = list(db.bookings.aggregate(top_users_pipeline))
    top_users = []
    for item in top_users_data:
        top_users.append({
            'id': str(item['user']['_id']),
            'name': item['user']['name'],
            'email': item['user']['email'],
            'booking_count': item['booking_count']
        })
    
    # Bookings trend (last 7 days)
    today = datetime.now().date()
    booking_trend = []
    for i in range(6, -1, -1):
        date = today - timedelta(days=i)
        start_datetime = datetime.combine(date, datetime.min.time())
        end_datetime = datetime.combine(date, datetime.max.time())
        
        count = db.bookings.count_documents({
            'created_at': {
                '$gte': start_datetime,
                '$lte': end_datetime
            }
        })
        booking_trend.append({
            'date': date.strftime('%Y-%m-%d'),
            'count': count
        })
    
    return render_template('admin_dashboard.html',
                         total_users=total_users,
                         total_bookings=total_bookings,
                         pending_bookings=pending_bookings,
                         confirmed_bookings=confirmed_bookings,
                         completed_bookings=completed_bookings,
                         cancelled_bookings=cancelled_bookings,
                         total_locations=total_locations,
                         bookings_by_city=bookings_by_city_formatted,
                         recent_bookings=recent_bookings,
                         top_users=top_users,
                         booking_trend=booking_trend)

@admin_bp.route('/bookings')
@admin_required
def bookings():
    db = get_db()
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', 'all')
    city_filter = request.args.get('city', 'all')
    per_page = 20
    
    skip = (page - 1) * per_page
    query = {}
    
    if status_filter != 'all':
        query['status'] = status_filter
    
    # If city filter, need to join with locations
    if city_filter != 'all':
        location_ids = [loc['_id'] for loc in db.locations.find({'city': city_filter})]
        query['location_id'] = {'$in': location_ids}
    
    bookings_data = Booking.get_all(status=query.get('status'), limit=per_page, skip=skip)
    bookings_list = [Booking.to_dict(b) for b in bookings_data]
    
    # Apply city filter if needed
    if city_filter != 'all':
        bookings_list = [b for b in bookings_list if b.get('location_city') == city_filter]
    
    total_bookings = db.bookings.count_documents(query)
    total_pages = (total_bookings + per_page - 1) // per_page
    
    # Get distinct cities for filter
    locations = Location.get_all_active()
    cities = list(set([loc['city'] for loc in locations]))
    cities.sort()
    
    # Create pagination object for template compatibility
    class Pagination:
        def __init__(self, items, page, per_page, total):
            self.items = items
            self.page = page
            self.per_page = per_page
            self.total = total
            self.pages = (total + per_page - 1) // per_page
            
        @property
        def has_prev(self):
            return self.page > 1
        
        @property
        def has_next(self):
            return self.page < self.pages
        
        @property
        def prev_num(self):
            return self.page - 1 if self.has_prev else None
        
        @property
        def next_num(self):
            return self.page + 1 if self.has_next else None
    
    bookings_pagination = Pagination(bookings_list, page, per_page, total_bookings)
    
    return render_template('admin_dashboard.html',
                         bookings=bookings_pagination,
                         cities=cities,
                         status_filter=status_filter,
                         city_filter=city_filter,
                         show_bookings=True)

@admin_bp.route('/update-booking-status/<booking_id>', methods=['POST'])
@admin_required
def update_booking_status(booking_id):
    booking = Booking.find_by_id(booking_id)
    
    if not booking:
        return jsonify({'success': False, 'message': 'Booking not found'}), 404
    
    new_status = request.form.get('status')
    
    if new_status not in ['pending', 'confirmed', 'completed', 'cancelled']:
        return jsonify({'success': False, 'message': 'Invalid status'}), 400
    
    try:
        Booking.update_status(booking_id, new_status)
        flash(f'Booking status updated to {new_status}.', 'success')
    except Exception as e:
        flash(f'Error updating status: {str(e)}', 'danger')
    
    return redirect(request.referrer or url_for('admin.dashboard'))

@admin_bp.route('/users')
@admin_required
def users():
    db = get_db()
    page = request.args.get('page', 1, type=int)
    per_page = 20
    skip = (page - 1) * per_page
    
    users_data = list(db.users.find({'is_verified': True})
                      .sort('created_at', -1)
                      .skip(skip)
                      .limit(per_page))
    
    # Add booking count for each user
    user_list = []
    for user in users_data:
        booking_count = Booking.count_bookings(user_id=str(user['_id']))
        user_list.append({
            'user': {
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email'],
                'phone': user['phone'],
                'created_at': user.get('created_at')
            },
            'booking_count': booking_count
        })
    
    total_users = db.users.count_documents({'is_verified': True})
    
    # Create pagination object
    class Pagination:
        def __init__(self, items, page, per_page, total):
            self.items = items
            self.page = page
            self.per_page = per_page
            self.total = total
            self.pages = (total + per_page - 1) // per_page
            
        @property
        def has_prev(self):
            return self.page > 1
        
        @property
        def has_next(self):
            return self.page < self.pages
        
        @property
        def prev_num(self):
            return self.page - 1 if self.has_prev else None
        
        @property
        def next_num(self):
            return self.page + 1 if self.has_next else None
    
    pagination = Pagination(user_list, page, per_page, total_users)
    
    return render_template('admin_dashboard.html',
                         users=user_list,
                         pagination=pagination,
                         show_users=True)

@admin_bp.route('/locations')
@admin_required
def locations():
    locations_data = Location.get_all()
    locations_list = [Location.to_dict(loc) for loc in locations_data]
    
    return render_template('admin_dashboard.html',
                         locations=locations_list,
                         show_locations=True)

@admin_bp.route('/add-location', methods=['POST'])
@admin_required
def add_location():
    try:
        name = request.form.get('name', '').strip()
        city = request.form.get('city', '').strip()
        address = request.form.get('address', '').strip()
        contact_number = request.form.get('contact_number', '').strip()
        email = request.form.get('email', '').strip()
        accepted_waste_types = request.form.get('accepted_waste_types', '').strip()
        operating_hours = request.form.get('operating_hours', '').strip()
        
        if not all([name, city, address, contact_number]):
            flash('Please fill all required fields.', 'danger')
            return redirect(url_for('admin.locations'))
        
        Location.create(
            name=name,
            city=city,
            address=address,
            contact_number=contact_number,
            email=email or None,
            accepted_waste_types=accepted_waste_types or None,
            operating_hours=operating_hours or None
        )
        
        flash('Location added successfully!', 'success')
    except Exception as e:
        flash(f'Failed to add location: {str(e)}', 'danger')
    
    return redirect(url_for('admin.locations'))

@admin_bp.route('/delete-location/<location_id>', methods=['POST'])
@admin_required
def delete_location(location_id):
    db = get_db()
    location = Location.find_by_id(location_id)
    
    if not location:
        return jsonify({'success': False, 'message': 'Location not found'}), 404
    
    # Check if location has bookings
    bookings_with_location = db.bookings.count_documents({'location_id': location['_id']})
    
    if bookings_with_location > 0:
        Location.delete(location_id)  # Soft delete (marks as inactive)
        return jsonify({'success': True, 'message': 'Location deactivated (has existing bookings)'}), 200
    
    try:
        # Hard delete if no bookings
        from bson.objectid import ObjectId
        db.locations.delete_one({'_id': ObjectId(location_id)})
        return jsonify({'success': True, 'message': 'Location deleted successfully'}), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@admin_bp.route('/statistics')
@admin_required
def statistics():
    db = get_db()
    # Comprehensive statistics
    stats = {
        'total_users': db.users.count_documents({'is_verified': True}),
        'total_bookings': db.bookings.count_documents({}),
        'pending_bookings': db.bookings.count_documents({'status': 'pending'}),
        'confirmed_bookings': db.bookings.count_documents({'status': 'confirmed'}),
        'completed_bookings': db.bookings.count_documents({'status': 'completed'}),
        'cancelled_bookings': db.bookings.count_documents({'status': 'cancelled'}),
    }
    
    return jsonify(stats)
