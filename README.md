# Student Score Analyzer

A simple, interactive command-line Python application designed to calculate, analyze, and provide feedback on student scores. This tool ensures data integrity through robust input validation and offers a seamless experience for processing multiple students.

## Features

- **Robust Input Validation:** Ensures users only enter numeric values within the valid range of 0 to 100. Provides clear error messages for invalid inputs (e.g., letters, symbols, or out-of-range numbers).
- **Automated Calculations:** Automatically calculates the average of three entered scores.
- **Pass/Fail Determination:** Evaluates the student's status based on a 50-point average threshold.
- **Performance Feedback:** Provides contextual feedback based on the final average:
  - **85 and above:** "Excellent performance!"
  - **70 to 84:** "Good job! Keep it up."
  - **Below 50:** "You can do better."
- **Multi-Student Processing:** Allows the user to continuously analyze scores for multiple students without restarting the program.

## Prerequisites

- Python 3.x installed on your system.
- No external libraries or dependencies are required (uses only built-in Python functions).

## How to Run

1. Ensure you have Python installed. You can verify this by running `python --version` or `python3 --version` in your terminal.
2. Save the provided Python code in a file named `score_analyzer.py` (or any name you prefer).
3. Open your terminal or command prompt.
4. Navigate to the directory where the file is saved.
5. Run the script using the following command:
   ```bash
   python score_analyzer.py
   ```
