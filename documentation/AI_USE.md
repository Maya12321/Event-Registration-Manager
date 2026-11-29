# AI Usage Documentation — Event Registration Manager

## Student 1
**Student Name:** Maya Chehab  
**Student ID:** 202605348  

## Tool 1: Gemini

### Questions Asked
- Shared `README.md` draft and code files to ask what sections were missing and how to format tables and links properly in Markdown.
- Asked for help designing at least 8 test cases covering normal inputs, invalid inputs, exact capacity limits, empty records, and missing or broken JSON files.
- Shared the `AttributeError` raised while testing `load_data()` and asked how to format my `test_record.md` file cleanly.

### Help Received
- Pointed out missing sections in my `README.md` (like `Data Storage`), fixed Markdown table formatting, and showed how to link `tests/test_record.md` properly.
- Helped organize 10 test scenarios with inputs and expected outputs so each test could be run cleanly without losing unsaved data between runs.
- Explained why `for event in data["events"]:` caused an `AttributeError` (it overwrote the `event` module name) and helped format the test table and bug fix log in `tests/test_record.md`.

---

## Tool 2: ChatGPT

### Questions Asked
- Asked for help breaking down the project requirements, required features, and deliverables into a step-by-step checklist.
- Asked what attributes and methods the `Event` and `EventManager` classes needed and how they should work together.
- Asked how to use GitHub properly for the project, including when to make branches, commits, pull requests, and merges.
- Asked what files and folders (`data.json`, `tests/`, and documentation files) should be included in the repository.
- Asked how to plan manual tests, handle file errors in `save_data()` and `load_data()`, and document a bug fix and retest.

### Help Received
- Explained the assignment requirements and how responsibilities should be split between `Event` and `EventManager`.
- Explained basic GitHub workflow steps (feature branches, commits, pull requests, and merging) and suggested a clean folder layout.
- Explained the difference between normal tests, edge cases, and invalid inputs, and reviewed my `try/except` error handling for saving and loading JSON files.
- Helped explain why the variable-shadowing bug in `load_data()` happened and how to write down the bug, fix, and retest in my test log.

---

### Work Done Independently

- **Coding:** Wrote and edited `main.py`, `event_manager.py`, and `data.json`, and connected them with the `Event` class.
- **Pseudocode and Flowchart:** Created my own pseudocode and flowchart for the Search Participant feature without AI generating them.
- **Testing and Bug Fixes:** Ran all 10 manual tests myself in the console, recorded all the actual outputs, fixed the `event` variable-shadowing bug in `load_data()`, and retested to confirm everything worked.
- **Documentation and Setup:** Set up the GitHub repository folders and files (`README.md`, `test_record.md`, and `AI_USE.md`) and reviewed all final text before submitting.

---
## Student 2
**Student Name:** Hasan Ismail  
**Student ID:** 202606237

## Tool Used: Gemini

### Questions Asked
* Asked how to structure the `Event` class in Python, including the attributes and methods needed to manage event capacities, confirmed participants, and a waiting list.
* Asked for guidance on implementing registration, cancellation with waiting-list promotion, and seat-calculation methods in `event.py`.

### Help Received
* Provided explanations and code examples for organizing `event.py` (`register_participant`, `cancel_participant`, `get_free_seats`, and `get_fill_percentage`) and handling duplicate signups and waiting-list order.

---

### Work Done Independently
* **Implementation and Integration:** Reviewed, adapted, and implemented `event.py` so its return values and methods integrated smoothly with `EventManager` and `main.py`.
* **Design Documentation:** Prepared the pseudocode and flowchart for the Register Participant feature.
---
