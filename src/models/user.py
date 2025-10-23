class User:
    def __init__(self, username:str, password:str, name:str, age:int,
                 gender:str, height:float, current_weight:float, goal_weight:float,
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
        self.maintain = self._calculate_maintain()
        self.gain = self._calculate_weight_gain()
        self.lose = self._calculate_weight_lose()

    def _calculate_bmr(self) -> float:
        # BMR formula:
        # Male: (10 × weight) + (6.25 × height) - (5 × age) + 5
        # Female: (10 × weight) + (6.25 × height) - (5 × age) - 161
        base = (10 * self.current_weight) + (6.25 * self.height) - (5 * self.age)

        if self.gender.lower() == "female":
            base = base - 161
        else:
            base = base + 5
        return base

    def _calculate_maintain(self) -> int:
        bmr = self._calculate_bmr()

        activity_multipliers = {
            "sedentary": 1.2,
            "lightly": 1.35,
            "moderately": 1.5,
            "highly": 1.7,
            "severely": 1.9,
        }
        # Get the multiplier default to sedentary if no activity record found
        multiplier = activity_multipliers.get(self.activity.lower(), 1.2)
        return int(bmr * multiplier)

    def _calculate_weight_lose(self) -> int:
        # maintenance - 500
        return int(self._calculate_maintain() - 500)

    def _calculate_weight_gain(self) -> int:
        # maintenance + 500
        return int(self._calculate_maintain() + 500)
