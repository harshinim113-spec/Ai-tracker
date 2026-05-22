import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="tasks.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT DEFAULT 'Pending',
                created_date TEXT NOT NULL
            )
        ''')
        # Check for missing columns (migration)
        self.cursor.execute("PRAGMA table_info(tasks)")
        columns = [column[1] for column in self.cursor.fetchall()]
        
        if 'category' not in columns:
            self.cursor.execute("ALTER TABLE tasks ADD COLUMN category TEXT DEFAULT 'General'")
        if 'due_date' not in columns:
            self.cursor.execute("ALTER TABLE tasks ADD COLUMN due_date TEXT")
        if 'subtask_data' not in columns:
            self.cursor.execute("ALTER TABLE tasks ADD COLUMN subtask_data TEXT DEFAULT '[]'")
            
        self.conn.commit()

    def add_task(self, task, priority, category='General', due_date=None, subtask_data='[]'):
        created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute('''
            INSERT INTO tasks (task, priority, category, due_date, subtask_data, status, created_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (task, priority, category, due_date, subtask_data, 'Pending', created_date))
        self.conn.commit()
        return self.cursor.lastrowid

    def get_tasks(self):
        self.cursor.execute('''
            SELECT id, task, priority, category, due_date, status, created_date, subtask_data 
            FROM tasks ORDER BY id DESC
        ''')
        return self.cursor.fetchall()

    def update_task_status(self, task_id, status):
        self.cursor.execute('UPDATE tasks SET status = ? WHERE id = ?', (status, task_id))
        self.conn.commit()

    def delete_task(self, task_id):
        self.cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        self.conn.commit()

    def get_stats(self):
        self.cursor.execute('SELECT status, COUNT(*) FROM tasks GROUP BY status')
        return dict(self.cursor.fetchall())

    def close(self):
        self.conn.close()
