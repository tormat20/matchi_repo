

class User:
    def __init__(self, name, surname, email, password, points):
        self.name = name
        self.surname = surname
        self.email = email
        self.password = password
        self.points = points

    def get_email(self):
        return self.email
    


