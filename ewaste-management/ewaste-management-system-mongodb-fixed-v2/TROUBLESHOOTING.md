# E-Waste Management System - Installation & Troubleshooting Guide

## Error: AttributeError: 'NoneType' object has no attribute 'users'

### Root Cause
This error occurs when MongoDB is not properly connected or initialized before the Flask application tries to access database collections.

### Solution

#### 1. Install MongoDB (if not already installed)

**For Windows:**
```bash
# Download and install MongoDB Community Server from:
# https://www.mongodb.com/try/download/community

# Or use Chocolatey:
choco install mongodb
```

**For Linux (Ubuntu/Debian):**
```bash
# Import MongoDB GPG key
curl -fsSL https://www.mongodb.org/static/pgp/server-7.0.asc | \
   sudo gpg -o /usr/share/keyrings/mongodb-server-7.0.gpg --dearmor

# Add MongoDB repository
echo "deb [ arch=amd64,arm64 signed-by=/usr/share/keyrings/mongodb-server-7.0.gpg ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" | \
   sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list

# Update and install
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start MongoDB service
sudo systemctl start mongod
sudo systemctl enable mongod
```

**For macOS:**
```bash
# Install using Homebrew
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB service
brew services start mongodb-community
```

#### 2. Verify MongoDB is Running

```bash
# Check MongoDB service status
# Linux:
sudo systemctl status mongod

# macOS:
brew services list | grep mongodb

# Windows:
# Check Services (services.msc) for "MongoDB Server"

# Test connection:
mongosh
# or
mongo
```

#### 3. Install Python Dependencies

```bash
cd ewaste-management-system-mongodb-fixed
pip install -r requirements.txt
```

#### 4. Configure Environment Variables (Optional)

Create a `.env` file:
```env
MONGODB_URI=mongodb://localhost:27017/ewaste_db
SECRET_KEY=your-secret-key-here
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

#### 5. Initialize the Database

```bash
python init_database.py
```

#### 6. Run the Application

```bash
python app.py
```

## Common Issues and Solutions

### Issue 1: "Connection refused" or "Connection timeout"

**Solution:**
- Ensure MongoDB service is running:
  ```bash
  # Linux
  sudo systemctl start mongod
  
  # macOS
  brew services start mongodb-community
  
  # Windows
  net start MongoDB
  ```

### Issue 2: "Authentication failed"

**Solution:**
- If you're using authentication, update the MONGODB_URI in config.py:
  ```python
  MONGODB_URI = 'mongodb://username:password@localhost:27017/ewaste_db'
  ```

### Issue 3: Port 27017 already in use

**Solution:**
- Check if another instance is running:
  ```bash
  sudo lsof -i :27017
  ```
- Kill the process or change the port in config.py

### Issue 4: Import errors

**Solution:**
```bash
pip install --upgrade pymongo flask flask-mail werkzeug
```

## Testing the Fix

### 1. Test Database Connection

```bash
python test_connection.py
```

Expected output:
```
✓ Successfully connected to MongoDB database: ewaste_db
✓ Database test passed!
```

### 2. Test Application Startup

```bash
python app.py
```

Expected output:
```
✓ Successfully connected to MongoDB database: ewaste_db
✓ Database indexes created successfully
 * Running on http://0.0.0.0:5000
```

### 3. Test User Registration

1. Navigate to: http://127.0.0.1:5000/auth/register
2. Fill in the registration form
3. Submit

If successful, you should see a success message and be redirected to OTP verification.

## Additional Configuration

### Email Configuration (for OTP)

To enable OTP email functionality:

1. **Gmail Setup:**
   - Enable 2-Factor Authentication
   - Generate an App Password: https://myaccount.google.com/apppasswords
   - Update config.py with your credentials

2. **Alternative Email Services:**
   - Update MAIL_SERVER, MAIL_PORT in config.py
   - Example for Outlook:
     ```python
     MAIL_SERVER = 'smtp-mail.outlook.com'
     MAIL_PORT = 587
     ```

## File Structure

```
ewaste-management-system-mongodb-fixed/
├── app.py                  # Main application file
├── config.py               # Configuration settings
├── database.py             # MongoDB connection (FIXED)
├── init_database.py        # Database initialization
├── requirements.txt        # Python dependencies
├── models/
│   ├── user.py            # User model
│   ├── admin.py           # Admin model
│   ├── booking.py         # Booking model
│   └── location.py        # Location model
├── routes/
│   ├── auth.py            # Authentication routes
│   ├── user.py            # User routes
│   └── admin.py           # Admin routes
├── templates/             # HTML templates
├── static/                # CSS, JS, images
└── utils/                 # Utility functions
```

## Key Changes Made

1. **database.py:**
   - Added connection timeout (5 seconds)
   - Added server connectivity test
   - Improved error messages
   - Added database initialization checks
   - Fixed BaseModel.update_one() method

2. **Better Error Handling:**
   - Clear error messages when MongoDB is not running
   - Helpful instructions on what to check
   - Connection status logging

## Need Help?

If you're still experiencing issues:

1. Check MongoDB logs:
   ```bash
   # Linux/macOS
   tail -f /var/log/mongodb/mongod.log
   
   # Windows
   # Check Event Viewer > Windows Logs > Application
   ```

2. Verify Python packages:
   ```bash
   pip list | grep -E "pymongo|flask|werkzeug"
   ```

3. Test MongoDB connectivity:
   ```bash
   mongosh ewaste_db
   ```

4. Check application logs for detailed error messages

## Default Credentials

**Admin Login:**
- Email: admin@ewaste.com
- Password: admin123

(Change these in production!)
