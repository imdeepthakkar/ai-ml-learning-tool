# CLAUDE.md - Development Guidelines

## Project Setup & Execution
- **Run Application:** `python learning_tool.py`
- **Install Dependencies:** `pip install -r requirements.txt`
- **Verify / Test:** Run manual TUI validations matching specifications.

## Code Conventions & Standards
- **Style:** Follow PEP 8 guidelines for code structure.
- **Type Hints:** Use type hints for all function arguments and return types.
- **Error Handling:** Avoid naked try-except blocks; catch explicit exceptions (`subprocess.CalledProcessError`, `requests.RequestException`, `IOError`) and log them cleanly.
- **TUI Management:** Clean stdout and restore console colors on SIGINT/SIGTERM.
- **Imports:** Place standard library imports before third-party libraries (`colorama`, `requests`).
