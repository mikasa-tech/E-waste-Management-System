# Quick Start Guide - E-Waste Management System

## The Problem You Encountered

**Error:** `AttributeError: 'NoneType' object has no attribute 'users'`

**Cause:** MongoDB was not running or not connected when the application started.

## Quick Fix (3 Steps)

### Step 1: Start MongoDB

**Windows:**
```bash
# Open Command Prompt as Administrator
net start MongoDB

# Or check if it's running:
sc query MongoDB
```

**Linux:**
```bash
sudo systemctl start mongod
sudo systemctl status mongod
```

**macOS:**
```bash
brew services start mongodb-community
brew services list | grep mongodb
```

### Step 2: Test MongoDB Connection

```bash
cd ewaste-management-system-mongodb-fixed
python test_mongodb.py
```

You should see:
```
✓ All tests passed!
MongoDB is ready for use!
```

### Step 3: Run the Application

```bash
python app.py
```

Expected output:
```
✓ Successfully connected to MongoDB database: ewaste_db
✓ Database indexes created successfully
 * Running on http://0.0.0.0:5000
```

## Access the Application

1. **Open your browser:** http://127.0.0.1:5000

2. **Register a new user:**
   - Go to: http://127.0.0.1:5000/auth/register
   - Fill in your details
   - Submit

3. **Admin access:**
   - Go to: http://127.0.0.1:5000/admin/login
   - Email: admin@ewaste.com
   - Password: admin123

## Still Getting Errors?

### MongoDB Not Installed?

**Windows:**
1. Download: https://www.mongodb.com/try/download/community
2. Run installer
3. Choose "Complete" installation
4. Install as Windows Service

**Linux (Ubuntu/Debian):**
```bash
wget -qO - https://www.mongodb.org/static/pgp/server-7.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu $(lsb_release -cs)/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
```

**macOS:**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

### Dependencies Missing?

```bash
pip install -r requirements.txt
```

### Email OTP Not Working?

The application will work even if email is not configured. Users will still be created, but OTP verification will fail silently. To fix:

1. Get a Gmail App Password:
   - Go to: https://myaccount.google.com/apppasswords
   - Generate password for "Mail"

2. Update `config.py`:
   ```python
   MAIL_USERNAME = 'your-email@gmail.com'
   MAIL_PASSWORD = 'your-app-password'
   ```

## What Was Fixed?

1. **database.py** - Added connection timeout and better error messages
2. **database.py** - Added server connectivity test
3. **database.py** - Fixed BaseModel.update_one() method
4. **Added test_mongodb.py** - To verify MongoDB connection
5. **Added better logging** - To see connection status

## Project Structure

```
ewaste-management-system-mongodb-fixed/
├── app.py                    # ← Start here
├── test_mongodb.py           # ← Test MongoDB first
├── config.py                 # ← Configure email here
├── database.py               # ← FIXED: MongoDB connection
├── init_database.py          # ← Initialize admin account
├── requirements.txt          # ← Install dependencies
├── TROUBLESHOOTING.md        # ← Detailed help
└── QUICKSTART.md            # ← This file
```

## Next Steps

1. **Customize the application:**
   - Edit templates in `templates/`
   - Modify styles in `static/css/`
   - Add features in `routes/`

2. **Initialize admin account:**
   ```bash
   python init_database.py
   ```

3. **Add locations:**
   - Login as admin
   - Go to "Manage Locations"
   - Add collection centers

4. **Production deployment:**
   - Change SECRET_KEY in config.py
   - Enable HTTPS
   - Set up proper email service
   - Configure MongoDB authentication

## Common Commands

```bash
# Start MongoDB
sudo systemctl start mongod        # Linux
brew services start mongodb-community  # macOS
net start MongoDB                  # Windows

# Stop MongoDB
sudo systemctl stop mongod         # Linux
brew services stop mongodb-community   # macOS
net stop MongoDB                   # Windows

# Check MongoDB status
sudo systemctl status mongod       # Linux
brew services list                 # macOS
sc query MongoDB                   # Windows

# Access MongoDB shell
mongosh
# or
mongo

# View logs
tail -f /var/log/mongodb/mongod.log  # Linux/macOS
```

## Support

If you need more help, check:
- **TROUBLESHOOTING.md** - Detailed solutions
- **MongoDB logs** - For connection issues
- **Application console** - For Python errors

## Summary

The main issue was **MongoDB not running**. The fixed version:
1. ✅ Tests MongoDB connection before starting
2. ✅ Provides clear error messages
3. ✅ Includes test scripts
4. ✅ Has better error handling

Now start MongoDB and run the app! 🚀
