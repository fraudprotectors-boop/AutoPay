class Trip:
    def __init__(self, trip_id, route, cost, status="Completed"):
        self.trip_id = trip_id
        self.route = route
        self.cost = cost
        self.status = status

    def __repr__(self):
        return f"Trip({self.trip_id}): {self.route} | ${self.cost} | Status: {self.status}"

# Logging 3 trips based on the Autopay trip logic
trip_logs = [
    Trip("T001", "Downtown to Airport", 45.00),
    Trip("T002", "Office to Home", 15.50),
    # The anomaly: A refunded route among the 3 trips
    Trip("T003", "Central Station to West End", 22.00, status="Refunded")
]

def check_anomalies(logs):
    print("--- Trip Log Report ---")
    for trip in logs:
        anomaly_flag = " [!] ANOMALY DETECTED" if trip.status == "Refunded" else ""
        print(f"{trip}{anomaly_flag}")

if __name__ == "__main__":
    check_anomalies(trip_logs)

