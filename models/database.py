import sqlite3
import os
from pathlib import Path

class DatabaseManager:
    """Manages SQLite database connection and initialization"""

    def __init__(self, db_path="monbudget_db.db"):
        self.db_path = db_path
        self.connection = None
        self.initialize_database()

    def get_connection(self):
        """Get database connection with row factory for dict-like access"""
        if self.connection is None:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row  # Enable column access by name
        return self.connection

    def close_connection(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None

    def initialize_database(self):
        """Initialize database and create tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Users table (only table we have so far)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        conn.commit()

    def execute_query(self, query, params=None):
        """Execute a query and return cursor"""
        conn = self.get_connection()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor

    def execute_commit(self, query, params=None):
        """Execute a query and commit changes"""
        conn = self.get_connection()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        conn.commit()
        return cursor

    def fetch_one(self, query, params=None):
        """Execute query and return one result as dict"""
        cursor = self.execute_query(query, params)
        result = cursor.fetchone()
        return dict(result) if result else None

    def fetch_all(self, query, params=None):
        """Execute query and return all results as list of dicts"""
        cursor = self.execute_query(query, params)
        results = cursor.fetchall()
        return [dict(row) for row in results]

# Global database instance
db_manager = DatabaseManager()