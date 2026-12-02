
import sqlite3

# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 10 - DATABASE SETUP
# ============================================

# STEP 1: Connect to SQLite database

connection = sqlite3.connect("database/trust_safety.db")

print("DATABASE CONNECTED SUCCESSFULLY")

# STEP 2: Create a cursor

cursor = connection.cursor()

# STEP 3: Create investigations table

cursor.execute("""
CREATE TABLE IF NOT EXISTS investigations (

    case_id INTEGER PRIMARY KEY AUTOINCREMENT,

    comment TEXT NOT NULL,

    predicted_category TEXT,

    risk_score REAL,

    risk_level TEXT,

    case_status TEXT DEFAULT 'Open'

)
""")

# STEP 4: Save database changes

connection.commit()

# STEP 5: Close database connection

connection.close()

print("INVESTIGATIONS TABLE CREATED SUCCESSFULLY")
print("DATABASE SETUP COMPLETED")
