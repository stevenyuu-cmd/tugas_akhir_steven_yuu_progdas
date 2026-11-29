
class Destination:
    def __init__(self, destination_id, name, city, category, description, ticket_price):
        self.destination_id = destination_id
        self.name = name
        self.city = city
        self.category = category
        self.description = description
        self.ticket_price = ticket_price

    def to_dict(self):
        return {
            "id": self.destination_id,
            "name": self.name,
            "city": self.city,
            "category": self.category,
            "description": self.description,
            "ticket_price": self.ticket_price
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["name"],
            data["city"],
            data["category"],
            data["description"],
            data["ticket_price"]
        )
