import event
import json

class EventManager:
    """Manages events, participant records, display output, and JSON persistence."""

    def __init__(self):
        self.events = {} # Map event_id -> Event instance
        self.participants = {} # Map participant_id -> participant name

    def add_event(self, event_id, name, capacity):
        # Reject duplicate IDs and zero/negative capacities so event state stays valid
        if event_id in self.events:
            return False, "Error: event already exists."

        if capacity <= 0:
            return False, "Error: event capacity invalid."

        ev = event.Event(event_id, name, capacity)
        self.events[event_id] = ev
        return True, "Event added successfully."

    def find_event(self, event_id):
        # Return matching Event instance, or None if not found
        if event_id in self.events:
            return self.events[event_id]

    def search_participants(self, pid):
        if pid in self.participants:
            name = self.participants[pid]
            confirmed = []
            waiting_list = []

            # Collect every event where this participant is confirmed or waiting
            for ev in self.events.values():
                if pid in ev.confirmed:
                    confirmed.append(ev)
                if pid in ev.waiting_list:
                    waiting_list.append(ev)

            print(f"Participant: {name} ({pid}) \n")

            if not confirmed and not waiting_list:
                print("Participant isn't registered in any event.")

            if confirmed:
                print("Confirmed Events:")
                for ev in confirmed:
                    print(f"{ev.event_id} - {ev.name}")

            if waiting_list:
                print("Waiting List:")
                for ev in waiting_list:
                    print(f"{ev.event_id} - {ev.name}")
        else:
            print("Participant ID not found.")

    def display_all_events(self):
        if not self.events:
            print("No events available.")
        else:
            for ev in self.events.values():
                print(f"Event ID: {ev.event_id}")
                print(f"Name: {ev.name}")
                print(f"Capacity: {ev.capacity}")

                # Print participant names without a trailing comma on the last item
                if ev.confirmed:
                    print("Confirmed Participants: ", end="")
                    for pid in ev.confirmed:
                        if pid == ev.confirmed[-1]:
                            print(self.participants[pid])
                        else:
                            print(self.participants[pid], end=", ")
                else:
                    print("No confirmed participants for this event.")

                if ev.waiting_list:
                    print("Waiting List: ", end="")
                    for pid in ev.waiting_list:
                        if pid == ev.waiting_list[-1]:
                            print(self.participants[pid])
                        else:
                            print(self.participants[pid], end=", ")
                else:
                    print("No waiting participants for this event.")

                print(f"Free Seats: {ev.get_free_seats()}")
                print(f"Fill Percentage: {ev.get_fill_percentage():.2f}%")
                print("---------------------------------")

    def save_data(self):
        # Convert Event objects into plain dictionaries for JSON serialization
        data = {
            "participants": self.participants,
            "events": []
        }
        for ev in self.events.values():
            event_data = {
                "event_id": ev.event_id,
                "name": ev.name,
                "capacity": ev.capacity,
                "confirmed": ev.confirmed,
                "waiting_list": ev.waiting_list
            }
            data["events"].append(event_data)

        try:
            with open("data.json", "w") as file:
                json.dump(data, file, indent=4)
        except PermissionError:
            print("The program has no permission to write to the file.")
        except OSError:
            print("Error in accessing or writing the file.")
        else:
            print("Data saved successfully!")

    def load_data(self):
        try:
            with open("data.json", "r") as file:
                data = json.load(file)

            # Replace in-memory state cleanly to avoid duplicating loaded records
            self.events.clear()
            self.participants = data["participants"]

            for ev in data["events"]:
                event_id = ev["event_id"]
                name = ev["name"]
                capacity = ev["capacity"]
                event_obj = event.Event(event_id, name, capacity)
                event_obj.confirmed = ev["confirmed"]
                event_obj.waiting_list = ev["waiting_list"]
                self.events[event_id] = event_obj

        except FileNotFoundError:
            print("File doesn't exist.")
        except json.JSONDecodeError:
            print("File invalid.")
        else:
            print("Data loaded successfully!")
