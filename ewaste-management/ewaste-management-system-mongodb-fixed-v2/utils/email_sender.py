from flask_mail import Mail, Message
import random
from datetime import datetime, timedelta

mail = Mail()

def init_mail(app):
    mail.init_app(app)

def generate_otp():
    """Generate a 6-digit OTP"""
    return str(random.randint(100000, 999999))

def send_otp_email(email, otp, name):
    """Send OTP verification email to user"""
    try:
        msg = Message(
            subject='E-Waste Management - Email Verification OTP',
            recipients=[email]
        )
        
        msg.html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; }}
                .header {{ background-color: #2ecc71; color: white; padding: 20px; text-align: center; border-radius: 5px 5px 0 0; }}
                .content {{ background-color: white; padding: 30px; border-radius: 0 0 5px 5px; }}
                .otp-box {{ background-color: #e8f5e9; border: 2px dashed #2ecc71; padding: 20px; text-align: center; margin: 20px 0; border-radius: 5px; }}
                .otp-code {{ font-size: 32px; font-weight: bold; color: #2ecc71; letter-spacing: 5px; }}
                .footer {{ text-align: center; margin-top: 20px; color: #666; font-size: 12px; }}
                .warning {{ color: #e74c3c; font-size: 14px; margin-top: 15px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🌱 E-Waste Management System</h1>
                </div>
                <div class="content">
                    <h2>Hello {name}!</h2>
                    <p>Thank you for registering with E-Waste Management System. To complete your registration, please verify your email address using the OTP below:</p>
                    
                    <div class="otp-box">
                        <p style="margin: 0; font-size: 14px; color: #666;">Your Verification Code</p>
                        <div class="otp-code">{otp}</div>
                    </div>
                    
                    <p>This OTP is valid for <strong>10 minutes</strong>. Please do not share this code with anyone.</p>
                    
                    <p>If you didn't request this verification, please ignore this email.</p>
                    
                    <p class="warning">⚠️ Do not share this OTP with anyone for security reasons.</p>
                    
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    
                    <p style="font-size: 14px; color: #666;">
                        Together, let's make e-waste disposal responsible and sustainable! ♻️
                    </p>
                </div>
                <div class="footer">
                    <p>&copy; 2024 E-Waste Management System. All rights reserved.</p>
                    <p>This is an automated email. Please do not reply.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False

def send_booking_confirmation(email, booking_data):
    """Send booking confirmation email"""
    try:
        msg = Message(
            subject='E-Waste Collection Booking Confirmed',
            recipients=[email]
        )
        
        msg.html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; }}
                .header {{ background-color: #3498db; color: white; padding: 20px; text-align: center; border-radius: 5px 5px 0 0; }}
                .content {{ background-color: white; padding: 30px; border-radius: 0 0 5px 5px; }}
                .info-box {{ background-color: #e3f2fd; padding: 15px; border-left: 4px solid #3498db; margin: 15px 0; }}
                .footer {{ text-align: center; margin-top: 20px; color: #666; font-size: 12px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>✅ Booking Confirmed</h1>
                </div>
                <div class="content">
                    <h2>Thank you for your booking!</h2>
                    <p>Your e-waste collection has been scheduled. Here are the details:</p>
                    
                    <div class="info-box">
                        <p><strong>Booking ID:</strong> #{booking_data.get('id')}</p>
                        <p><strong>Collection Center:</strong> {booking_data.get('location_name')}</p>
                        <p><strong>Pickup Address:</strong> {booking_data.get('pickup_address')}</p>
                        <p><strong>Preferred Date:</strong> {booking_data.get('preferred_date')}</p>
                        <p><strong>Preferred Time:</strong> {booking_data.get('preferred_time')}</p>
                        <p><strong>Waste Type:</strong> {booking_data.get('waste_type')}</p>
                    </div>
                    
                    <p>Our team will contact you shortly to confirm the pickup details.</p>
                    
                    <p style="font-size: 14px; color: #666;">
                        Thank you for contributing to a cleaner environment! ♻️🌍
                    </p>
                </div>
                <div class="footer">
                    <p>&copy; 2024 E-Waste Management System. All rights reserved.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False