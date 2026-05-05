from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from models.user import User, OTPVerification
from utils.email_sender import send_otp_email, generate_otp
from utils.validators import validate_email, validate_password, validate_phone, validate_otp
from datetime import datetime, timedelta
from bson.objectid import ObjectId

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    # Check if user is already logged in
    if 'user_id' in session:
        return redirect(url_for('user.dashboard'))
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        phone = request.form.get('phone', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        if not all([name, email, phone, password, confirm_password]):
            flash('All fields are required.', 'danger')
            return render_template('register.html')
        
        # Email validation
        is_valid, msg = validate_email(email)
        if not is_valid:
            flash(f'Invalid email: {msg}', 'danger')
            return render_template('register.html')
        
        # Phone validation
        is_valid, msg = validate_phone(phone)
        if not is_valid:
            flash(msg, 'danger')
            return render_template('register.html')
        
        # Password validation
        is_valid, msg = validate_password(password)
        if not is_valid:
            flash(msg, 'danger')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html')
        
        # Check if user already exists
        existing_user = User.find_by_email(email)
        if existing_user:
            flash('Email already registered. Please login.', 'warning')
            return redirect(url_for('auth.login'))
        
        # Create new user
        try:
            new_user = User.create(name, email, password, phone)
            
            # Generate and send OTP
            otp = generate_otp()
            expires_at = datetime.utcnow() + timedelta(minutes=10)
            
            OTPVerification.create(new_user['_id'], otp, expires_at)
            
            # Send OTP email
            if send_otp_email(email, otp, name):
                session['pending_verification_user_id'] = str(new_user['_id'])
                flash('Registration successful! Please check your email for OTP verification.', 'success')
                return redirect(url_for('auth.verify_otp'))
            else:
                flash('Registration successful but failed to send OTP. Please contact support.', 'warning')
                return redirect(url_for('auth.login'))
                
        except Exception as e:
            flash(f'Registration failed: {str(e)}', 'danger')
            return render_template('register.html')
    
    return render_template('register.html')

@auth_bp.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp():
    if 'pending_verification_user_id' not in session:
        flash('No pending verification. Please register first.', 'warning')
        return redirect(url_for('auth.register'))
    
    user_id = session['pending_verification_user_id']
    user = User.find_by_id(user_id)
    
    if not user:
        session.pop('pending_verification_user_id', None)
        flash('User not found. Please register again.', 'danger')
        return redirect(url_for('auth.register'))
    
    if user.get('is_verified'):
        session.pop('pending_verification_user_id', None)
        flash('Email already verified. Please login.', 'info')
        return redirect(url_for('auth.login'))
    
    if request.method == 'POST':
        otp_input = request.form.get('otp', '').strip()
        
        is_valid, msg = validate_otp(otp_input)
        if not is_valid:
            flash(msg, 'danger')
            return render_template('verify_otp.html', email=user['email'])
        
        # Check OTP
        otp_record = OTPVerification.find_valid_otp(user_id, otp_input)
        
        if not otp_record:
            flash('Invalid or expired OTP. Please try again.', 'danger')
            return render_template('verify_otp.html', email=user['email'])
        
        # Mark OTP as used and verify user
        try:
            OTPVerification.mark_as_used(otp_record['_id'])
            User.verify_user(user_id)
            
            session.pop('pending_verification_user_id', None)
            flash('Email verified successfully! You can now login.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash(f'Verification failed: {str(e)}', 'danger')
            return render_template('verify_otp.html', email=user['email'])
    
    return render_template('verify_otp.html', email=user['email'])

@auth_bp.route('/resend-otp', methods=['POST'])
def resend_otp():
    if 'pending_verification_user_id' not in session:
        return jsonify({'success': False, 'message': 'No pending verification'}), 400
    
    user_id = session['pending_verification_user_id']
    user = User.find_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    try:
        # Generate new OTP
        otp = generate_otp()
        expires_at = datetime.utcnow() + timedelta(minutes=10)
        
        OTPVerification.create(user['_id'], otp, expires_at)
        
        # Send OTP email
        if send_otp_email(user['email'], otp, user['name']):
            return jsonify({'success': True, 'message': 'OTP sent successfully'}), 200
        else:
            return jsonify({'success': False, 'message': 'Failed to send OTP'}), 500
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    # Check if user is already logged in
    if 'user_id' in session:
        user = User.find_by_id(session['user_id'])
        if user and user.get('is_verified'):
            return redirect(url_for('user.dashboard'))
        else:
            session.clear()
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        remember = request.form.get('remember', False)
        
        if not email or not password:
            flash('Email and password are required.', 'danger')
            return render_template('login.html')
        
        user = User.find_by_email(email)
        
        if not user or not User.check_password(user, password):
            flash('Invalid email or password.', 'danger')
            return render_template('login.html')
        
        if not user.get('is_verified'):
            session['pending_verification_user_id'] = str(user['_id'])
            flash('Please verify your email first.', 'warning')
            return redirect(url_for('auth.verify_otp'))
        
        # Set session
        session['user_id'] = str(user['_id'])
        session['user_name'] = user['name']
        session['user_email'] = user['email']
        if remember:
            session.permanent = True
        
        flash(f'Welcome back, {user["name"]}!', 'success')
        
        next_page = request.args.get('next')
        if next_page:
            return redirect(next_page)
        return redirect(url_for('user.dashboard'))
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))
