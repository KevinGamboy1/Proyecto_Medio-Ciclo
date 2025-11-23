import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    # Default to a local mysql connection if not set
    # Format: mysql+pymysql://username:password@host/db_name
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+pymysql://root:root@127.0.0.1/flask_crud_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
