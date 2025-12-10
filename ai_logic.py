import random

class SmartAI:
    def __init__(self):
        self.user_history = {"rock": 0, "paper": 0, "scissors": 0}

    def record_user_choice(self, choice):
        if choice in self.user_history:
            self.user_history[choice] += 1

    def get_ai_choice(self):
        # If no history, pick random
        if sum(self.user_history.values()) == 0:
            return random.choice(["rock", "paper", "scissors"])

        # Find user's most frequently used move
        most_used = max(self.user_history, key=self.user_history.get)

        # Counter-strategy: AI picks what beats user's frequent move
        if most_used == "rock":
            return "paper"          # AI beats rock
        elif most_used == "paper":
            return "scissors"       # AI beats paper
        elif most_used == "scissors":
            return "rock"           # AI beats scissors
