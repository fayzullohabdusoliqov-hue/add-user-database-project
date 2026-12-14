import sqlite3

class Database:
    def __init__(self):
        self.connection = sqlite3.connect("users")
        self.cursor = self.connection.cursor()

    def create_table(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS users(
                                    key INTEGER PRIMARY KEY,
                                    first_name VARCHAR,
                                    sur_name VARCHAR,
                                    age INTEGER,
                                    school VARCHAR
                               )""")

    def get_users(self):
        return self.cursor.execute("SELECT * FROM users").fetchall()
    def get_user(self, key):
        return self.cursor.execute("SELECT * FROM users WHERE key=?", (key,)).fetchone()

    def post_user(self, first_name, sur_name, age, school):
        self.cursor.execute("INSERT INTO users (first_name, sur_name, age, school) VALUES (?, ?, ?, ?) ", (first_name, sur_name, age, school))
        self.connection.commit()

    def patch_user(self, key, first_name, sur_name, age, school):
        self.cursor.execute("UPDATE users SET first_name=?, sur_name=?, age=?, school=? WHERE key=?", (first_name, sur_name, age, school, key))
        self.connection.commit()

    def delete_user(self, key):
        self.cursor.execute("DELETE FROM users WHERE key=?", (key,))
        self.connection.commit()

db = Database()
db.create_table()