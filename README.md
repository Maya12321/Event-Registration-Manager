# Event Registration Manager

## Project Description

The **Event Registration Manager** is a console-based application that helps organizers manage events with limited seating without messy spreadsheets or double-bookings. It keeps track of each event's capacity, automatically confirms signups while seats are open, and places extra registrants on a fair waiting list. If someone cancels, the system automatically moves the next person in line into the open seat. It also gives organizers a quick summary of open and filled seats and lets participants easily check which events they are confirmed or waiting for.

## Features

- **Adding events** with unique IDs, names, and positive capacities.
- **Registering participants** by ID while rejecting duplicate signups for the same event.
- **Cancelling registrations** for confirmed or waiting participants.
- **Managing waiting lists** in first-in, first-out order and promoting the next person when a confirmed seat opens.
- **Displaying all events** with confirmed names, waiting names, free seats, and fill percentage, as well as searching for a participant's confirmed and waiting events.
- **Saving and loading** event and participant data.

## Technologies Used

- Python 3 (Python 3.10+ for `match`/`case` syntax)
- JSON (`data.json`) for data storage
- Git and GitHub for version control

## Project Structure

| File | Purpose |
|:---:|:---|
| `main.py` | Main program and interactive console menu |
| `event.py` | `Event` class managing seats, waiting lists, cancellations, and seat stats |
| `event_manager.py` | `EventManager` class managing events, participant lookups, display, and JSON save/load |
| `data.json` | Stored application data for events and participants |

## How to Run the Program

1. **Prerequisites:** Make sure **Python 3.10 or newer** is installed on your machine.
2. **Open the project folder:** Open your terminal, command prompt, or Visual Studio Code and navigate to the project directory containing `main.py`, `event.py`, `event_manager.py`, and `data.json`.
3. **Run the application:** Execute:
   ```bash
   python main.py
## Menu Guide

| Option | Function | Explanation |
|:--:|:---:|:---|
| 1 | Adding an event | Creates a new event with a unique ID, name, and positive seat capacity. |
| 2 | Registering a participant | Signs a participant up for an event by ID, blocks duplicate signups for the same event, and either confirms a seat or adds them to the end of the waiting list. |
| 3 | Cancelling a registration | Removes a participant from an event—promoting the first person on the waiting list if a confirmed spot opens, or removing a waiting participant while keeping the rest of the line in order. |
| 4 | Displaying all events | Shows each event's confirmed and waiting participant names, open seats, and the percentage of seats filled. |
| 5 | Searching for a participant | Looks up a participant by ID and lists every event where they are confirmed or on the waiting list. |
| 6 | Saving data | Writes the current events, seat capacities, and participant lists to `data.json` so nothing is lost when the program closes. |
| 7 | Loading data | Reads previously saved events and registrations back from `data.json` into the program so you can continue where you left off. |
| 8 | Exiting | Closes the program cleanly. |

## Data Storage

Application data is persisted in `data.json`, which stores:
- **`participants`**: A dictionary mapping each participant ID to their name.
- **`events`**: A list of event objects containing `event_id`, `name`, `capacity`, `confirmed` (list of confirmed participant IDs), and `waiting_list` (list of waiting participant IDs in order).
- Selecting **Saving data** serializes `participants` and all events into `data.json` using Python's `json` module with basic file error handling. 
- Selecting **Loading data** reads `data.json`, restores `participants` and `Event` instances, and reports errors if the file is missing or invalid JSON.

## Testing

Testing was performed manually through the console menu across normal workflows, boundary/exact-limit conditions, invalid inputs, empty states, and file errors (missing or corrupted JSON). During Save/Load testing, a bug in `load_data()` (`AttributeError` caused by a loop variable shadowing the `event` module) was discovered, fixed, and retested until all cases passed.

The detailed test record containing all individual test cases, inputs, expected/actual results, and defect notes is available in [`tests/test_record.md`](tests/test_record.md).

## Team Members and Contributions

**Member 1 information:**  
**Name:** Hasan Ismail  
**ID:** 202606237
**Contributions:**  
- Created the `Event` class (`event.py`).
- Wrote the Register Participant pseudocode and flowchart.

**Member 2 information:**  
**Name:** Maya Chehab  
**ID:** 202605348  
**Contributions:**  
- Created the `EventManager` class (`event_manager.py`).
- Wrote the Search Participants pseudocode and flowchart.
- Created `main.py` and `data.json`.
- Worked on the report, AI usage documentation, testing, and presentation preparation.
