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

    def patch_first_name(self, key, first_name):
        self.cursor.execute("UPDATE users SET first_name=? WHERE key=?", (first_name, key))
        self.connection.commit()
    def patch_sur_name(self, key, sur_name):
        self.cursor.execute("UPDATE users SET sur_name=? WHERE key=?", (sur_name, key))
        self.connection.commit()
    def patch_age(self, key, age):
        self.cursor.execute("UPDATE users SET age=? WHERE key=?", (age, key))
        self.connection.commit()
    def patch_school(self, key, school):
        self.cursor.execute("UPDATE users SET school=? WHERE key=?", (school, key))
        self.connection.commit()

    def delete_user(self, key):
        self.cursor.execute("DELETE FROM users WHERE key=?", (key,))
        self.connection.commit()