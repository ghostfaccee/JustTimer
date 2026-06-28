import sqlite3
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

class DB:
    def __init__(self, db_path: str = 'timer.db'):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('CREATE TABLE IF NOT EXISTS sessions (id INTEGER PRIMARY KEY AUTOINCREMENT, duration INTEGER, status TEXT NOT NULL)')
            conn.commit()

    def save_session(self, duration: int, status: str):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO sessions (duration, status) VALUES (?, ?)', (duration, status))
            conn.commit()

    def get_stats(self) -> Dict[str, Any]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as count, SUM(duration) as total_seconds FROM sessions WHERE status = \'completed\'')
            row = cursor.fetchone()
            count = row[0] or 0
            total_seconds = row[1] or 0
            return {
                'count' : count,
                'total' : total_seconds,
            }
    
    def clear_all(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM sessions')
            conn.commit()