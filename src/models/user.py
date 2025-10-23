class User:
    def __init__(self, username:str, password:str, name:str, age:int,
                 gender:bool, height:int, current_weight:float, goal_weight:float,
                 activity:str):
        # Auth
        self.username = username  # I should hash this
        self.password = password  # I should hash this

        # Personal info
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.current_weight = current_weight
        self.goal_weight = goal_weight
        self.activity = activity

        # To be Calculated
        self.maintain = 0
        self.gain = 0
        self.lose = 0

