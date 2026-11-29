
class Trip:
    def __init__(self, trip_id, trip_name, destination, start_date, end_date, total_budget):
        self.trip_id = trip_id
        self.trip_name = trip_name
        self.destination = destination
        self.start_date = start_date
        self.end_date = end_date
        self.total_budget = total_budget

    def to_dict(self):
        return {
            "id": self.trip_id,
            "trip_name": self.trip_name,
            "destination": self.destination,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "total_budget": self.total_budget
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["trip_name"],
            data["destination"],
            data["start_date"],
            data["end_date"],
            data["total_budget"]
        )
