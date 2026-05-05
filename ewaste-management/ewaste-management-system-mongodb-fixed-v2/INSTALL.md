# Quick Installation Guide

## Prerequisites

1. **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
2. **MongoDB 4.4+** - [Download MongoDB](https://www.mongodb.com/try/download/community)
3. **pip** - Usually comes with Python

## Installation Steps

### Step 1: Install MongoDB

#### Windows:
1. Download MongoDB Community Server
2. Run the installer (keep default settings)
3. MongoDB will start automatically as a service

#### macOS:
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt-get update
sudo apt-get install -y mongodb
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

### Step 2: Setup Project

#### Option A: Automatic Setup (Linux/macOS)
```bash
chmod +x setup.sh
./setup.sh
```

#### Option B: Manual Setup (All Platforms)

1. **Create Virtual Environment**
```bash
python -m venv venv
```

2. **Activate Virtual Environment**

Linux/macOS:
```bash
source venv/bin/activate
```

Windows:
```cmd
venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure Email (Optional)**

Copy `.env.example` to `.env` and update:
```bash
cp .env.example .env
```

Edit `.env` and add your Gmail credentials:
```env
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

**Getting Gmail App Password:**
1. Go to Google Account → Security
2. Enable 2-Step Verification
3. Go to App Passwords
4. Generate password for "Mail"

### Step 3: Initialize Database
```bash
python init_database.py
```

### Step 4: Test MongoDB Connection (Optional)
```bash
python test_connection.py
```

### Step 5: Run Application
```bash
python app.py
```

Or use the run script:
```bash
./run.sh  # Linux/macOS
```

## Access the Application

- **Main Site**: http://localhost:5000
- **Admin Panel**: http://localhost:5000/admin/login

### Default Admin Credentials
- **Email**: admin@ewaste.com
- **Password**: admin123

**⚠️ Change the password immediately after first login!**

## Common Issues

### MongoDB Not Running
```bash
# Check status
sudo systemctl status mongodb

# Start MongoDB
sudo systemctl start mongodb
```

### Port 5000 Already in Use
```bash
# Find process
lsof -i :5000

# Kill process
kill -9 <PID>
```

### Email Not Sending
1. Use Gmail App Password (not regular password)
2. Enable "Less secure app access" (if not using 2FA)
3. Check firewall settings for port 587

### Dependencies Installation Failed
```bash
# Upgrade pip
pip install --upgrade pip

# Try installing again
pip install -r requirements.txt
```

## Verification Checklist

- [ ] Python 3.8+ installed
- [ ] MongoDB installed and running
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] Database initialized
- [ ] Application runs without errors
- [ ] Can access http://localhost:5000
- [ ] Admin login works

## Next Steps

1. Register a new user account
2. Verify email with OTP
3. Create a test booking
4. Login to admin panel
5. Explore the dashboard

## Getting Help

If you encounter issues:
1. Check MongoDB is running: `sudo systemctl status mongodb`
2. Verify Python version: `python --version`
3. Check dependencies: `pip list`
4. Review error messages in console
5. Check MongoDB logs: `/var/log/mongodb/mongod.log`

## Production Deployment

For production use:
1. Use environment variables for sensitive data
2. Change SECRET_KEY in config
3. Use production WSGI server (gunicorn)
4. Enable HTTPS
5. Set up MongoDB replica set
6. Configure proper logging
7. Use reverse proxy (nginx/Apache)

Example with gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```
