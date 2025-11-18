class User :
    
    def __init__(self,first_name,last_name,nick_name) :
        self.first_name = first_name
        self.last_name = last_name
        self.nick_name = nick_name

    def show_inf(self) :
        print(f"first name : {self.first_name}\nlast_name : {self.last_name}\nnick_name : {self.nick_name}\n")

user1 = User("Supavit","Plubcheen","Pun")
user2 = User("Tung","Sahur","wood")
user3 = User("Water","Bottle","H2O")

user1.show_inf()
user2.show_inf()
user3.show_inf()