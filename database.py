import sqlite3
import json
from datetime import datetime
import os

DATABASE_PATH = 'health_tracker.db'

def get_db_connection():
    """Create a database connection."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with required tables."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create patients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            age INTEGER,
            gender TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create predictions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            prediction TEXT NOT NULL,
            probability REAL NOT NULL,
            features_json TEXT NOT NULL,
            recommendations_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

def save_patient(name, email, age, gender):
    """Save or update patient information. Returns patient_id."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if patient exists
    cursor.execute('SELECT id FROM patients WHERE email = ?', (email,))
    existing = cursor.fetchone()
    
    if existing:
        # Update existing patient
        patient_id = existing['id']
        cursor.execute('''
            UPDATE patients 
            SET name = ?, age = ?, gender = ?
            WHERE id = ?
        ''', (name, age, gender, patient_id))
    else:
        # Insert new patient
        cursor.execute('''
            INSERT INTO patients (name, email, age, gender)
            VALUES (?, ?, ?, ?)
        ''', (name, email, age, gender))
        patient_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    return patient_id

def save_prediction(patient_id, prediction, probability, features, recommendations):
    """Save a prediction record."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    features_json = json.dumps(features)
    recommendations_json = json.dumps(recommendations)
    
    cursor.execute('''
        INSERT INTO predictions (patient_id, prediction, probability, features_json, recommendations_json)
        VALUES (?, ?, ?, ?, ?)
    ''', (patient_id, prediction, probability, features_json, recommendations_json))
    
    prediction_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return prediction_id

def get_patient_by_email(email):
    """Retrieve patient information by email."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM patients WHERE email = ?', (email,))
    patient = cursor.fetchone()
    conn.close()
    return dict(patient) if patient else None

def get_patient_by_id(patient_id):
    """Retrieve patient information by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM patients WHERE id = ?', (patient_id,))
    patient = cursor.fetchone()
    conn.close()
    return dict(patient) if patient else None

def get_patient_predictions(patient_id, limit=None):
    """Retrieve all predictions for a patient."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = '''
        SELECT * FROM predictions 
        WHERE patient_id = ? 
        ORDER BY created_at DESC
    '''
    
    if limit:
        query += f' LIMIT {limit}'
    
    cursor.execute(query, (patient_id,))
    predictions = cursor.fetchall()
    conn.close()
    
    # Convert to list of dicts and parse JSON fields
    result = []
    for pred in predictions:
        pred_dict = dict(pred)
        pred_dict['features'] = json.loads(pred_dict['features_json'])
        pred_dict['recommendations'] = json.loads(pred_dict['recommendations_json'])
        result.append(pred_dict)
    
    return result

def get_all_patients():
    """Retrieve all patients."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM patients ORDER BY created_at DESC')
    patients = cursor.fetchall()
    conn.close()
    return [dict(patient) for patient in patients]

def get_patient_stats(patient_id):
    """Get statistics for a patient."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Total predictions
    cursor.execute('SELECT COUNT(*) as count FROM predictions WHERE patient_id = ?', (patient_id,))
    total_predictions = cursor.fetchone()['count']
    
    # Latest prediction
    cursor.execute('''
        SELECT prediction, probability, created_at 
        FROM predictions 
        WHERE patient_id = ? 
        ORDER BY created_at DESC 
        LIMIT 1
    ''', (patient_id,))
    latest = cursor.fetchone()
    
    # Condition distribution
    cursor.execute('''
        SELECT prediction, COUNT(*) as count 
        FROM predictions 
        WHERE patient_id = ? 
        GROUP BY prediction
    ''', (patient_id,))
    distribution = cursor.fetchall()
    
    conn.close()
    
    return {
        'total_predictions': total_predictions,
        'latest_prediction': dict(latest) if latest else None,
        'condition_distribution': [dict(d) for d in distribution]
    }

# Initialize database on module import
if not os.path.exists(DATABASE_PATH):
    init_db()
