from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from models.booking import Booking
from models.location import Location
from models.user import User
from utils.decorators import verified_required
from utils.email_sender import send_booking_confirmation
from datetime import datetime

user_bp = Blueprint('user', __name__)

@user_bp.route('/dashboard')
@verified_required
def dashboard():
    user_id = session.get('user_id')
    
    # Get user's booking statistics
    total_bookings = Booking.count_bookings(user_id=user_id)
    pending_bookings = Booking.count_bookings(status='pending', user_id=user_id)
    completed_bookings = Booking.count_bookings(status='completed', user_id=user_id)
    
    # Get recent bookings
    recent_bookings_data = Booking.find_by_user(user_id, limit=5)
    recent_bookings = [Booking.to_dict(b) for b in recent_bookings_data]
    
    return render_template('user_dashboard.html',
                         total_bookings=total_bookings,
                         pending_bookings=pending_bookings,
                         completed_bookings=completed_bookings,
                         recent_bookings=recent_bookings)

@user_bp.route('/booking', methods=['GET', 'POST'])
@verified_required
def booking():
    if request.method == 'POST':
        try:
            user_id = session.get('user_id')
            location_id = request.form.get('location_id')
            waste_type = request.form.get('waste_type', '').strip()
            waste_description = request.form.get('waste_description', '').strip()
            quantity_estimate = request.form.get('quantity_estimate', '').strip()
            pickup_address = request.form.get('pickup_address', '').strip()
            preferred_date = request.form.get('preferred_date')
            preferred_time = request.form.get('preferred_time', '').strip()
            contact_number = request.form.get('contact_number', '').strip()
            special_instructions = request.form.get('special_instructions', '').strip()
            
            # Validation
            if not all([location_id, waste_type, pickup_address, preferred_date, preferred_time, contact_number]):
                flash('Please fill in all required fields.', 'danger')
                return redirect(url_for('user.booking'))
            
            # Validate date (must be today or future)
            booking_date = datetime.strptime(preferred_date, '%Y-%m-%d').date()
            if booking_date < datetime.now().date():
                flash('Pickup date cannot be in the past.', 'danger')
                return redirect(url_for('user.booking'))
            
            # Convert date to datetime for MongoDB
            booking_datetime = datetime.combine(booking_date, datetime.min.time())
            
            # Create booking
            new_booking = Booking.create(
                user_id=user_id,
                location_id=location_id,
                waste_type=waste_type,
                pickup_address=pickup_address,
                preferred_date=booking_datetime,  # Use datetime instead of date
                preferred_time=preferred_time,
                contact_number=contact_number,
                waste_description=waste_description or None,
                quantity_estimate=quantity_estimate or None,
                special_instructions=special_instructions or None
            )
            
            # Send confirmation email
            location = Location.find_by_id(location_id)
            user = User.find_by_id(user_id)
            
            booking_data = {
                'id': str(new_booking['_id']),
                'location_name': location['name'],
                'pickup_address': pickup_address,
                'preferred_date': preferred_date,
                'preferred_time': preferred_time,
                'waste_type': waste_type
            }
            send_booking_confirmation(user['email'], booking_data)
            
            flash('Booking created successfully! You will receive a confirmation email shortly.', 'success')
            return redirect(url_for('user.my_bookings'))
            
        except Exception as e:
            flash(f'Failed to create booking: {str(e)}', 'danger')
            return redirect(url_for('user.booking'))
    
    # GET request - show booking form
    locations = Location.get_all_active()
    cities = list(set([loc['city'] for loc in locations]))
    cities.sort()
    
    return render_template('booking.html', cities=cities)

@user_bp.route('/get-locations/<city>')
@verified_required
def get_locations(city):
    locations = Location.find_by_city(city)
    return jsonify([Location.to_dict(loc) for loc in locations])

@user_bp.route('/my-bookings')
@verified_required
def my_bookings():
    user_id = session.get('user_id')
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    skip = (page - 1) * per_page
    bookings_data = Booking.find_by_user(user_id, limit=per_page, skip=skip)
    bookings = [Booking.to_dict(b) for b in bookings_data]
    
    total_bookings = Booking.count_bookings(user_id=user_id)
    total_pages = (total_bookings + per_page - 1) // per_page
    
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
    
    bookings_pagination = Pagination(bookings, page, per_page, total_bookings)
    
    return render_template('user_dashboard.html',
                         bookings=bookings_pagination,
                         show_all_bookings=True)

@user_bp.route('/cancel-booking/<booking_id>', methods=['POST'])
@verified_required
def cancel_booking(booking_id):
    user_id = session.get('user_id')
    booking = Booking.find_by_id(booking_id)
    
    if not booking:
        return jsonify({'success': False, 'message': 'Booking not found'}), 404
    
    # Check if booking belongs to current user
    if str(booking['user_id']) != user_id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    # Check if booking can be cancelled
    if booking['status'] in ['completed', 'cancelled']:
        return jsonify({'success': False, 'message': 'Cannot cancel this booking'}), 400
    
    try:
        Booking.update_status(booking_id, 'cancelled')
        return jsonify({'success': True, 'message': 'Booking cancelled successfully'}), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
