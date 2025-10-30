# ==========================================================
# FILE: database_utils.py
# ==========================================================
import sqlite3
from bcrypt import hashpw, gensalt, checkpw
import datetime
import pandas as pd
import json

DB_NAME = 'heartguard.db'

def init_db():
    """Initializes the SQLite database and creates tables if they don't exist."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # 1. Users Table (Stores user credentials securely)
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash BLOB NOT NULL
        )
    ''')

    # 2. Predictions History Table (Stores user's assessment results)
    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            input_data TEXT,  -- Stored as a JSON string for all input parameters
            prediction INTEGER,
            probability REAL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    conn.close()

# --- User Authentication Functions ---

def register_user(username, password):
    """Adds a new user to the database after securely hashing the password."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        # Hash the password using bcrypt
        password_bytes = password.encode('utf-8')
        hashed_password = hashpw(password_bytes, gensalt())
        
        c.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", 
                  (username, hashed_password))
        conn.commit()
        return True, "Registration successful!"
    except sqlite3.IntegrityError:
        return False, "Username already exists."
    except Exception as e:
        return False, f"An error occurred: {e}"
    finally:
        conn.close()

def verify_user(username, password):
    """Verifies a user's credentials and returns their ID."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,))
    result = c.fetchone()
    conn.close()

    if result:
        user_id, password_hash = result
        # Check the password hash against the stored hash
        if checkpw(password.encode('utf-8'), password_hash):
            return user_id
    return None

# --- Prediction History Functions ---

def save_prediction(user_id, input_data, prediction, probability):
    """Saves a prediction result to the history table. Input data is converted to JSON."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # Convert the Python dictionary to a JSON string for storage
    input_data_json = json.dumps(input_data) 
    
    c.execute("INSERT INTO predictions (user_id, input_data, prediction, probability) VALUES (?, ?, ?, ?)",
              (user_id, input_data_json, prediction, probability))
    conn.commit()
    conn.close()

def get_prediction_history(user_id):
    """Fetches all prediction records for a given user as a DataFrame."""
    conn = sqlite3.connect(DB_NAME)
    history_df = pd.read_sql_query(
        "SELECT timestamp, prediction, probability, input_data FROM predictions WHERE user_id = ? ORDER BY timestamp DESC", 
        conn, params=(user_id,)
    )
    conn.close()
    return history_df

# Ensure the database is initialized when this file is imported
init_db()