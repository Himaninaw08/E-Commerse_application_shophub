# MySQL Database Configuration
# To switch to MySQL, replace the DATABASES setting in config/settings.py with this:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('DB_NAME', 'ecommerce_db'),
        'USER': os.getenv('DB_USER', 'root'),
        'PASSWORD': os.getenv('DB_PASSWORD', ''),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '3306'),
    }
}

# MySQL Setup Instructions:
# 1. Install MySQL Server
# 2. Set root password: ALTER USER 'root'@'localhost' IDENTIFIED BY 'password123';
# 3. Create database: CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
# 4. Install mysqlclient: pip install mysqlclient
# 5. Update .env file with your MySQL credentials
# 6. Delete db.sqlite3 and run migrations again
