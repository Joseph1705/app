import sqlite3
import bcrypt
from models.database import db_manager

class UserModel:
    """Handles user-related database operations"""

    @staticmethod
    def create_user(full_name, email, password):
        """Create a new user with hashed password"""
        # Hash the password
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        try:
            cursor = db_manager.execute_commit('''
                INSERT INTO users (full_name, email, password_hash)
                VALUES (?, ?, ?)
            ''', (full_name, email, password_hash.decode('utf-8')))

            return cursor.lastrowid  # Return the user ID
        except sqlite3.IntegrityError:
            return None  # Email already exists

    @staticmethod
    def authenticate_user(email, password):
        """Authenticate user and return user data if successful"""
        user = db_manager.fetch_one('SELECT * FROM users WHERE email = ?', (email,))

        if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
            # Remove password hash from returned data for security
            user_data = dict(user)
            del user_data['password_hash']
            return user_data
        return None

    @staticmethod
    def get_user_by_id(user_id):
        """Get user data by ID (without password hash)"""
        user = db_manager.fetch_one('SELECT id, full_name, email, created_at FROM users WHERE id = ?', (user_id,))
        return user

    @staticmethod
    def get_user_by_email(email):
        """Get user data by email (without password hash)"""
        user = db_manager.fetch_one('SELECT id, full_name, email, created_at FROM users WHERE email = ?', (email,))
        return user

    @staticmethod
    def user_exists(email):
        """Check if user exists by email"""
        result = db_manager.fetch_one('SELECT id FROM users WHERE email = ?', (email,))
        return result is not None