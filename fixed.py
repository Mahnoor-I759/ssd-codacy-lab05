import os
import sqlite3
import secrets

# Fix 1: Use an environment variable instead of a hardcoded string
DB_PASSWORD = os.environ.get('DB_PASSWORD')

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Fix 2: Use parameterized queries (using ?) to prevent SQL Injection
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchall()

def generate_token():
    # Fix 3: Use 'secrets' module for secure random numbers
    return str(secrets.randbelow(900000) + 100000)

# Fix 4: Removed the unused_count variable

print(get_user('admin'))
print(generate_token())
