import sqlite3
import hashlib
from datetime import date

import sqlite3


def get_date():
    return date.today().isoformat()


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("database.db")
        self.conn.row_factory = sqlite3.Row
        self.cur = self.conn.cursor()

    def close(self):
        self.conn.close()

    def add_user(self, name, email, password):
        try:
            self.cur.execute(
                "INSERT INTO users (name,email,password) VALUES (?, ?, ?)",
                (name, email, password)
            )
            self.conn.commit()
        except sqlite3.IntegrityError as e:
            print("Failed to add user:", e)
        else:
            print("User added successfully")


        

    def get_user(self,columns = None, email = None, id = None):
        """
        Fetch user data as a dict.
        columns: list of column names to fetch. If None, fetches all columns.
        Identify user by email or id.
        """
        if id is None and email is None:
            print("Provide a valid ID or email")
            return None
        
        if columns:
            selected_columns = ", ".join(columns)
        else:
            selected_columns = "*"

        if id:
            self.cur.execute(f"SELECT {selected_columns} FROM users WHERE id = ?", (id,))
            row = self.cur.fetchone()

        if email:
            self.cur.execute(f"SELECT {selected_columns} FROM users WHERE email = ?", (email,))
            row = self.cur.fetchone()
    
        if row:
            return dict(row)  
        print("No user found")
        return None

    def add_user_to_event(self):

    def change_user(self, column, value , email = None, id = None):
        """
        changes user-column to its new value 
        """
        if id is None and email is None:
            print("Provide a valid ID or email")
            return None

        points = self.get_user_points(email=email,id=id)
        print("before : ", points)
        if id:
            self.cur.execute(f"UPDATE users SET {column} = {value} WHERE id = ?", (id,))
            self.conn.commit()

        if email:
            self.cur.execute(f"UPDATE users SET {column} = {value} WHERE email = ?", (email,))
            self.conn.commit()

        points = self.get_user_points(email=email,id=id)
        print("after : ", points)

    def get_user_points(self,email= None, id = None):
        result = self.get_user(columns=["points"],email=email, id=id)
        if result:
           return result["points"]
        return None
    
        
    def get_user_count(self):
        try:
            self.cur.execute("""
            SELECT COUNT(*) AS count FROM users;
            """)
            row = self.cur.fetchone()
        except sqlite3.IntegrityError as e:
            print("Failed to create get number of rows:", e)
        print("Number of users :", row["count"])
        return row["count"]

    def drop_user_table(self):
        self.cur.execute("DROP TABLE IF EXISTS users")
        self.conn.commit()

    def add_event(self,num_players):
        try:
            self.cur.execute(
                        "INSERT INTO events (num_players) VALUES (?)",
                        (num_players,)
                    )
            
            self.conn.commit()
            print("Successfully added event")
        except sqlite3.Error as e:
            print("Failed to add event", e)

    def add_player_to_event(self, event_id, user_id, court=None):
        try:
            self.cur.execute("""
                INSERT INTO event_players (event_id, user_id)
                VALUES (?, ?)
            """, (event_id, user_id,))
            
            self.conn.commit()
            print("Successfully added player")
        except sqlite3.Error as e:
            print("Failed to add player", e)

    def init_tables(self):
        self.create_user_table()
        self.create_court_table()
        self.create_events_table()
        self.create_events_player_table()


    # ------------------------- Tables -----------------------------
    
    def create_user_table(self):
        try:
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT UNIQUE,
                    password TEXT,
                    points INTEGER DEFAULT 1000
                );
            """)
            self.conn.commit()

        except sqlite3.IntegrityError as e:
            print("Failed to create user table:", e)
        else:
            print("User table created successfully")

    def create_court_table(self):
        try:
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS courts(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    court INTEGER,
                    user_id INTEGER,
                    user_name TEXT,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                );
            """)
            self.conn.commit()
            print("Court table has been created successfully")
        except sqlite3.Error as e:
            print("Failed to create court table:", e)

    def create_events_table(self):
        try:
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS events(
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_date TEXT DEFAULT (date('now')),
                    num_players INTEGER
                );
            """)
            self.conn.commit()
            print("Court table has been created successfully")
        except sqlite3.Error as e:
            print("Failed to create court table:", e)
        

            

    def create_events_player_table(self):
        try:
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS event_players(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id INTEGER,
                    user_id INTEGER,
                    court INTEGER,
                    FOREIGN KEY(event_id) REFERENCES events(event_id),
                    FOREIGN KEY(user_id) REFERENCES users(id)
                );
            """)
            self.conn.commit()
            print("Event player- table has been created successfully")
        except sqlite3.Error as e:
            print("Failed to create Event player- table:", e)
        


    # ------------------------- Views -----------------------------
    #  
    def create_leaderboard_view(self):
        """Create a view-table of the leaderboard with regards to the points"""
        try: 
            self.cur.execute("DROP VIEW IF EXISTS leaderboard")
            self.cur.execute("""
            CREATE VIEW leaderboard AS
            SELECT *
            FROM users
            ORDER BY points DESC
            """)
            self.conn.commit()
            print("Leaderboard view created sucessfully")
        except sqlite3.IntegrityError as e:
            print("Failed to create leaderboard view:", e)

    


