# Test Record — Event Registration Manager

## Overview

This document records the manual console testing performed for the **Event Registration Manager** across all core features (event creation, participant registration, cancellation and waiting-list management, event display and participant search, and JSON save/load) as well as boundary conditions, invalid inputs, empty states, and file errors. 

## Test Summary Table

| ID | Test Scenario | Input / Situation | Expected Result | Actual Result | Status | Tester |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T1** | Missing File, Empty Records & Valid Event Creation | <ul><li>Start with no `data.json`</li><li>Enter `7` (Load data)</li><li>Enter `4` (Display all events)</li><li>Enter `5` -> `P10` (Search unknown ID)</li><li>Enter `1` -> `E1`, `Coding Lab`, `2` (Add event)</li><li>Enter `4` (Display all events)</li><li>Enter `8` (Exit)</li></ul> | <ul><li>`7` prints `"File doesn't exist."`</li><li>First `4` prints `"No events available."`</li><li>`5` prints `"Participant ID not found."`</li><li>`1` prints `"Event added successfully."`</li><li>Second `4` displays `E1` with `2` free seats and `0.00%` fill</li><li>`8` exits cleanly</li></ul> | Matched expected output: missing file and empty states were handled cleanly, `E1` was added and displayed with `2` free seats (`0.00%` fill), and `8` printed `"Goodbye!"`. | **Pass** | Maya |
| **T2** | Invalid Event Inputs & Menu Validation | <ul><li>Enter `9` (invalid menu choice)</li><li>Enter `1` -> `E1`, `First Event`, `2`</li><li>Enter `1` -> `E1`, `Duplicate Event`, `3`</li><li>Enter `1` -> `E2`, `Zero Cap`, `0`</li><li>Enter `1` -> `E2`, `Neg Cap`, `-4`</li><li>Enter `1` -> `E2`, `Valid Event`, `"abc"`, then `1`</li><li>Enter `4` and `8`</li></ul> | <ul><li>`9` prints `"Invalid input. Please enter a valid option."`</li><li>Duplicate `E1` prints `"Error: event already exists."`</li><li>Capacities `0` and `-4` print `"Error: event capacity invalid."`</li><li>`"abc"` prints `"Error: Capacity should be a number."` and re-prompts until `1` succeeds</li></ul> | Matched expected output: all invalid menu and capacity inputs were rejected or re-prompted cleanly, and only valid `E1` and `E2` were stored. | **Pass** | Maya |
| **T3** | Exact Capacity Limit & Waiting List Overflow | <ul><li>Create `E1` (`Coding Lab`, capacity `2`)</li><li>Register `P1` (`Lina`) and `P2` (`Tariq`)</li><li>Register `P3` (`Nour`) and `P4` (`Ziad`)</li><li>Enter `4` (Display all events)</li><li>Enter `8` (Exit)</li></ul> | <ul><li>`P1` and `P2` confirm (`"Success: Added to confirmed seats."`)</li><li>`P3` and `P4` join waiting list (`"Notice: Added to waiting list."`)</li><li>`4` shows `Lina, Tariq` confirmed, `Nour, Ziad` waiting, `0` free seats, `100.00%` fill</li></ul> | Matched expected output: `P1` and `P2` filled capacity `2`, `P3` and `P4` were placed in FIFO waiting order, and occupancy showed `0` free seats and `100.00%` fill. | **Pass** | Maya |
| **T4** | Duplicate Registration & Unknown Event ID | <ul><li>Create `E1` (`Coding Lab`, `2`)</li><li>Enter `2` -> `E999` (unknown event)</li><li>Enter `2` -> `E1`, `P1`, `Lina`</li><li>Enter `2` -> `E1`, `P1` (duplicate signup)</li><li>Enter `4` and `8`</li></ul> | <ul><li>`E999` prints `"No event was found."`</li><li>First `P1` signup succeeds</li><li>Duplicate `P1` prints `"Error: Already registered."` without duplicating `Lina` or changing seat counts</li></ul> | Matched expected output: unknown event and duplicate signup were both rejected, and `E1` retained 1 confirmed participant (`50.00%` fill). | **Pass** | Maya |
| **T5** | Cancelling Confirmed Participant & Promoting Waiting List | <ul><li>Create `E1` (`Coding Lab`, `2`)</li><li>Register `P1` (`Lina`), `P2` (`Tariq`), `P3` (`Nour`), `P4` (`Ziad`)</li><li>Enter `3` -> `E1`, `P1` (cancel confirmed)</li><li>Enter `4` (Display all events)</li><li>Enter `5` -> `P3` (Search promoted participant)</li><li>Enter `8`</li></ul> | <ul><li>`3` prints `"Participant removed from confirmed."` and promotes `P3` (`Nour`)</li><li>`4` shows `Tariq, Nour` confirmed and `Ziad` waiting</li><li>`5` lists `E1 - Coding Lab` under `Confirmed Events:` for `Nour (P3)`</li></ul> | Matched expected output: `P1` was removed, `P3` moved from waiting to confirmed while `P4` remained waiting, and search reflected `P3`'s promotion. | **Pass** | Maya |
| **T6** | Cancelling Waiting Participant Without Changing Order | <ul><li>Create `E1` (`Coding Lab`, `2`)</li><li>Register `P1`–`P5` (`Lina`, `Tariq`, `Nour`, `Ziad`, `Rami`)</li><li>Enter `3` -> `E1`, `P4` (cancel middle waiting participant)</li><li>Enter `4` and `8`</li></ul> | <ul><li>`3` prints `"Participant removed from waiting list."`</li><li>`4` shows `Lina, Tariq` confirmed and `Nour, Rami` waiting in original order (`0` free seats, `100.00%` fill)</li></ul> | Matched expected output: `Ziad` (`P4`) was removed from the waiting list while `Nour` and `Rami` stayed in exact FIFO order. | **Pass** | Maya |
| **T7** | Cancelling Unregistered ID & Empty Waiting List Cancellation | <ul><li>Create `E2` (`Talk`, `1`)</li><li>Register `P1` (`Lina`)</li><li>Enter `3` -> `E2`, `P999` (unregistered ID)</li><li>Enter `3` -> `E2`, `P1` (cancel with empty waiting list)</li><li>Enter `4` and `8`</li></ul> | <ul><li>`P999` prints `"Error: Participant not found."`</li><li>Cancelling `P1` prints `"Participant removed from confirmed."`</li><li>`4` shows no confirmed or waiting participants, `1` free seat, `0.00%` fill</li></ul> | Matched expected output: unregistered ID was rejected safely, and cancelling `P1` with an empty waiting list restored `1` free seat (`0.00%` fill). | **Pass** | Maya |
| **T8** | Participant Search Across Confirmed and Waiting Events | <ul><li>Create `E1` (`Coding Lab`, `2`) and `E2` (`Talk`, `1`)</li><li>Register `P2` (`Tariq`) in `E1`</li><li>Register `P1` (`Lina`) and `P2` in `E2`</li><li>Enter `5` -> `P2` (Search participant)</li><li>Enter `8`</li></ul> | <ul><li>`5` prints `Participant: Tariq (P2)`</li><li>Lists `E1 - Coding Lab` under `Confirmed Events:`</li><li>Lists `E2 - Talk` under `Waiting List:`</li></ul> | Matched expected output: search accurately listed `E1` as confirmed and `E2` as waiting for `Tariq (P2)`. | **Pass** | Maya |
| **T9** | Save Data & Load Data Persistence (No Duplicates) | <ul><li>**Initial Run:** Create `E1` (`Coding Lab`, `2`), register `P1`–`P3`, save (`6`), exit (`8`), reopen `main.py`, load (`7`)</li><li>**Retest:** Repeat setup, save (`6`), exit (`8`), reopen, call `7` twice, then `4` and `8`</li></ul> | <ul><li>`6` prints `"Data saved successfully!"`</li><li>`7` prints `"Data loaded successfully!"`</li><li>Restores `E1`, `participants`, confirmed list (`Lina, Tariq`), and waiting list (`Nour`) without duplicating records</li></ul> | **Initial Run:** Raised `AttributeError: 'dict' object has no attribute 'Event'` on line 135 of `event_manager.py` during `load_data()` (see Defect Log below). **Retest after fix:** Passed completely with no duplicated records. | **Fail -> Pass** | Maya |
| **T10** | Corrupted JSON File Handling | <ul><li>Write `{invalid json` into `data.json`</li><li>Run `main.py`</li><li>Enter `7` (Load data)</li><li>Enter `8` (Exit)</li></ul> | <ul><li>`7` catches `JSONDecodeError` and prints `"File invalid."`</li><li>Returns cleanly to the menu without crashing</li></ul> | Matched expected output: printed `"File invalid."` and returned to the main menu cleanly. | **Pass** | Maya |

## Defect & Fix Log (Found During Testing)

### `AttributeError` When Loading Saved Events (`T9`)

* **Test Case:** `T9` (Save Data & Load Data Persistence)
* **Actual Output Before Fix:**
  ```text
  Exception has occurred: AttributeError
  'dict' object has no attribute 'Event'
    File ".../event_manager.py", line 135, in load_data
      event_obj = event.Event(event_id, name, capacity)
  ```
* **Root Cause:**
  In `event_manager.py`, the `for` loop inside `load_data()` used the variable name `event` (`for event in data["events"]:`), which shadowed the imported `event` module (`import event`). When line 135 executed `event.Event(...)`, Python tried to access `.Event` on the dictionary item instead of the `event` module.

* **Code Before Fix (`event_manager.py`):**
  ```python
  for event in data["events"]:
      event_id = event["event_id"]
      name = event["name"]
      capacity = event["capacity"]
      event_obj = event.Event(event_id, name, capacity)
      event_obj.confirmed = event["confirmed"]
      event_obj.waiting_list = event["waiting_list"]
      self.events[event_id] = event_obj
  ```
* **Code After Fix (`event_manager.py`):**
  ```python
  for ev in data["events"]:
      event_id = ev["event_id"]
      name = ev["name"]
      capacity = ev["capacity"]
      event_obj = event.Event(event_id, name, capacity)
      event_obj.confirmed = ev["confirmed"]
      event_obj.waiting_list = ev["waiting_list"]
      self.events[event_id] = event_obj
  ```
* **Resolution Status:** Fixed and retested in `T9` — loading data now restores `Event` instances and participant records without errors or duplication.
