
class Budget:
    def __init__(self, total_budget, transport=0, accommodation=0, food=0, tickets=0):
        self.total_budget = total_budget
        self.transport = transport
        self.accommodation = accommodation
        self.food = food
        self.tickets = tickets

    def calculate_total(self):
        return (
            self.transport
            + self.accommodation
            + self.food
            + self.tickets
        )

    def calculate_remaining(self):
        return self.total_budget - self.calculate_total()

    def is_over_budget(self):
        return self.calculate_remaining() < 0
