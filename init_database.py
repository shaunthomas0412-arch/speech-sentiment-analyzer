import sqlite3
import os

# ==========================================
# Create database folder
# ==========================================

os.makedirs("database", exist_ok=True)

# ==========================================
# Connect SQLite database
# ==========================================

conn = sqlite3.connect(
    "database/speech_data.db"
)

cursor = conn.cursor()

# ==========================================
# Create table
# ==========================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS speech_analysis (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    audio_file TEXT,

    language TEXT,

    transcription TEXT,

    sentiment TEXT,

    compound_score REAL,

    positive_score REAL,

    neutral_score REAL,

    negative_score REAL,

    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)

""")

# ==========================================
# Save changes
# ==========================================

conn.commit()

# ==========================================
# Close database
# ==========================================

conn.close()

print("Database initialized successfully.")