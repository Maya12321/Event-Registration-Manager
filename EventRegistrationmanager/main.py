import event_manager

def main():
    print("Welcome to the Event Registration Manager")

    manager = event_manager.EventManager()

    # Keep showing the menu until the user chooses option 8 to exit
    while True:
        print("        Menu        ")
        print("--------------------")
        print("1. Adding an event")
        print("2. Registering a participant")
        print("3. Cancelling a registration")
        print("4. Displaying all events")
        print("5. Searching for a participant")
        print("6. Saving data")
        print("7. Loading data")
        print("8. Exiting")
        print()

        choice = input("Please choose one of the options by number: ")

        match choice:
            case "1":
                event_id = input("Enter event ID: ")
                name = input("Enter event name: ")
                # Ask for capacity until capacity is a number
                while True:
                    try:
                        capacity = int(input("Enter event capacity: "))
                        break
                    except ValueError:
                        print("Error: Capacity should be a number.")

                success, message = manager.add_event(event_id, name, capacity)
                print(message)

            case "2":
                event_id = input("Enter event ID: ")
                ev = manager.find_event(event_id)
                if ev is None:
                    print("No event was found.")
                else:
                    pid = input("Enter participant ID to register: ")
                    # Reuse existing name if ID is already known; otherwise ask for it
                    if pid not in manager.participants:
                        name = input("Enter participant name: ")
                    else:
                        name = manager.participants[pid]

                    success, message = ev.register_participant(pid)
                    # Only record a new participant if registration was accepted
                    if success and pid not in manager.participants:
                        manager.participants[pid] = name
                    print(message)

            case "3":
                # Cancel a confirmed or waiting registration for the selected event
                event_id = input("Enter event ID: ")
                ev = manager.find_event(event_id)
                if ev is None:
                    print("No event was found.")
                else:
                    pid = input("Enter participant ID to cancel: ")
                    success, message = ev.cancel_participant(pid)
                    print(message)

            case "4":
                # Display all events, participant lists, free seats, and fill %
                manager.display_all_events()

            case "5":
                # Look up a participant's confirmed and waiting events by ID
                pid = input("Enter participant ID: ")
                manager.search_participants(pid)

            case "6":
                # Persist current events and participants to data.json
                manager.save_data()

            case "7":
                # Restore saved events and participants from data.json
                manager.load_data()

            case "8":
                print("Goodbye!")
                break

            case _:
                print("Invalid input. Please enter a valid option.")

if __name__ == "__main__":
    main()
