class User:
    def __init__(self , user_id , login ,last_name , first_name , middle_name):
        self.user_id = user_id
        self.last_name = last_name
        self.login = login
        self.first_name = first_name
        self.middle_name = middle_name

        self.role_name = None
        