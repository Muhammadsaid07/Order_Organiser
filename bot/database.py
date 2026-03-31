import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="orders.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()
        # Drop existing table to apply new schema if needed (in dev)
        # cursor.execute("DROP TABLE IF EXISTS orders") 
        cursor.execute("DROP TABLE IF EXISTS users")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                type TEXT,
                details TEXT,
                name TEXT,
                phone TEXT,
                location TEXT,
                status TEXT DEFAULT 'pending',
                final_price REAL,
                created_at TIMESTAMP
            )
        """,)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                language TEXT DEFAULT 'uz',
                name TEXT,
                phone TEXT,
                location TEXT
            )
        """)
        self.conn.commit()

    def get_all_users(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT user_id FROM users")
        return [row[0] for row in cursor.fetchall()]

    def clear_all_data(self):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM orders")
        cursor.execute("DELETE FROM users")
        self.conn.commit()

    def set_user_lang(self, user_id, lang):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO users (user_id, language) VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET language = EXCLUDED.language
        """, (user_id, lang))
        self.conn.commit()

    def update_user_info(self, user_id, name, phone, location):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO users (user_id, name, phone, location) VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET 
                name = EXCLUDED.name,
                phone = EXCLUDED.phone,
                location = EXCLUDED.location
        """, (user_id, name, phone, location))
        self.conn.commit()

    def get_user_info(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT name, phone, location FROM users WHERE user_id = ?", (user_id,))
        row = cursor.fetchone()
        if row:
            return {
                'name': row[0] or "Noma'lum",
                'phone': row[1] or "Noma'lum",
                'location': row[2] or "Noma'lum"
            }
        return {'name': "Noma'lum", 'phone': "Noma'lum", 'location': "Noma'lum"}

    def get_user_lang(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT language FROM users WHERE user_id = ?", (user_id,))
        result = cursor.fetchone()
        return result[0] if result else 'uz'

    def add_order(self, user_id, order_type, details, name, phone, location):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO orders (user_id, type, details, name, phone, location, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (user_id, order_type, details, name, phone, location, datetime.now()))
        self.conn.commit()
        return cursor.lastrowid

    def update_status(self, order_id, status):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
        self.conn.commit()

    def set_final_price(self, order_id, price):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE orders SET final_price = ?, status = 'price_set' WHERE id = ?", (price, order_id))
        self.conn.commit()

    def get_order(self, order_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE id = ?", (order_id,))
        row = cursor.fetchone()
        if row:
            return {
                'id': row[0],
                'user_id': row[1],
                'type': row[2],
                'details': row[3],
                'name': row[4],
                'phone': row[5],
                'location': row[6],
                'status': row[7],
                'final_price': row[8],
                'created_at': row[9]
            }
        return None

db = Database()
