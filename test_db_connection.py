from dotenv import load_dotenv
import os
import pymysql

load_dotenv()

# Get the DATABASE_URL from environment
db_url = os.environ.get('DATABASE_URL')
print(f"DATABASE_URL from .env: {db_url}")

# Try to parse and connect
if db_url:
    # Parse the URL manually
    # Format: mysql+pymysql://username:password@host/database
    parts = db_url.replace('mysql+pymysql://', '').split('@')
    user_pass = parts[0].split(':')
    host_db = parts[1].split('/')
    
    username = user_pass[0]
    password = user_pass[1] if len(user_pass) > 1 else ''
    host = host_db[0]
    database = host_db[1] if len(host_db) > 1 else ''
    
    print(f"\nParsed connection details:")
    print(f"  Username: {username}")
    print(f"  Password: {'*' * len(password)} ({len(password)} characters)")
    print(f"  Host: {host}")
    print(f"  Database: {database}")
    
    print("\nAttempting to connect...")
    try:
        connection = pymysql.connect(
            host=host,
            user=username,
            password=password,
            database=database
        )
        print("✓ Connection successful!")
        connection.close()
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure MySQL is running")
        print("2. Verify the password is correct")
        print("3. Check if the database exists")
        print("4. If using Docker, ensure the port is exposed (3306)")
else:
    print("DATABASE_URL not found in environment variables!")
