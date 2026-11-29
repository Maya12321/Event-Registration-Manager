# AI Usage Documentation — Event Registration Manager

**Student Name:** Maya Chehab  
**Student ID:** 202605348  
**Project:** Event Registration Manager  

---

## Tool 1: Gemini

### Questions Asked
- I shared my draft `README.md` and code files to ask what sections were missing and how to format tables and links properly in Markdown.
- I asked for help designing at least 8 test cases covering normal inputs, invalid inputs, exact capacity limits, empty records, and missing or broken JSON files.
- I shared an `AttributeError` I ran into while testing `load_data()` and asked how to format my `test_record.md` file cleanly.

### Help Received
- Pointed out missing sections in my `README.md` (like `Data Storage`), fixed Markdown table formatting, and showed how to link `tests/test_record.md` properly.
- Helped organize 10 test scenarios with inputs and expected outputs so each test could be run cleanly without losing unsaved data between runs.
- Explained why `for event in data["events"]:` caused an `AttributeError` (it overwrote the `event` module name) and helped format the test table and bug fix log in `tests/test_record.md`.

---

## Tool 2: ChatGPT

### Questions Asked
- I asked for help breaking down the project requirements, required features, and deliverables into a step-by-step checklist.
- I asked what attributes and methods the `Event` and `EventManager` classes needed and how they should work together.
- I asked how to use GitHub properly for the project, including when to make branches, commits, pull requests, and merges.
- I asked what files and folders (`data.json`, `tests/`, and documentation files) should be included in the repository.
- I asked how to plan manual tests, handle file errors in `save_data()` and `load_data()`, and document a bug fix and retest.

### Help Received
- Explained the assignment requirements and how responsibilities should be split between `Event` and `EventManager`.
- Explained basic GitHub workflow steps (feature branches, commits, pull requests, and merging) and suggested a clean folder layout.
- Explained the difference between normal tests, edge cases, and invalid inputs, and reviewed my `try/except` error handling for saving and loading JSON files.
- Helped explain why the variable-shadowing bug in `load_data()` happened and how to write down the bug, fix, and retest in my test log.

---

## Work I Did Myself

- **Coding:** I wrote and edited `main.py`, `event_manager.py`, and `data.json`, and connected them with the `Event` class.
- **Pseudocode and Flowchart:** I created my own pseudocode and flowchart for the Search Participant feature without AI generating them.
- **Testing and Bug Fixes:** I ran all 10 manual tests myself in the console, recorded all the actual outputs, fixed the `event` variable-shadowing bug in `load_data()`, and retested to confirm everything worked.
- **Documentation and Setup:** I set up the GitHub repository folders and files (`README.md`, `test_record.md`, and `AI_USE.md`) and reviewed all final text before submitting.
