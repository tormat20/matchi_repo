
from env_database.database import Database
from env_python.user_interaction import User

def main():
    db = Database()
    db.drop_user_table() #Only use if you have changed names in the tables in database.py
    db.create_user_table()
    #db.get_user()
    db.add_user("Tor Mattsson","tor@tor.com","mypassword")
    db.add_user("adam Mattsson","yaya@tor.com","mypassword")
    db.add_user("anden Mattsson","yayayaya@tor.com","mypassword")
    db.add_user("Tor Mattsson","yayayaya@tor.com","mypassword")
    db.get_user_count()
    db.add_user("Tor Mattsson","toar@tor.com","mypassword")
    db.get_user_count()
    db.get_user(email= "tor@tor.com")
    db.change_user(column ="points",value = 2000,email = "tor@tor.com")
    db.close


if __name__ == "__main__":
    main()

