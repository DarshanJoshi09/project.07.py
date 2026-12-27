# Multi-Utility Toolkit (Python)

A menu-driven command-line application built in Python that brings together everyday utilities—such as date/time calculations, mathematical tools, random data generators, UUID creation, custom file handling, and module exploration—into one simple interface.

---

## Features

1. **Datetime and Time Operations**
   - Display the current date and time
   - Calculate the difference (in days) between two dates
   - Format dates into a custom `DD-MM-YYYY` format
   - Interactive Stopwatch and Countdown Timer

2. **Mathematical Operations**
   - Calculate the factorial of a number
   - Solve compound interest
   - Perform trigonometric calculations (`sin`, `cos`, `tan`)
   - Calculate the area of a circle

3. **Random Data Generation**
   - Generate random numbers within a custom range
   - Create a list of random numbers
   - Generate random passwords and 4-digit OTPs

4. **Generate Unique Identifiers (UUID)**
   - Generate unique version-4 UUIDs using Python's `uuid` module

5. **File Operations (Custom Module)**
   - Uses a separate custom module (`file_helper.py`) to create, write, read, and append text files

6. **Explore Module Attributes (`dir()`)**
   - Dynamically inspect available functions and attributes inside Python modules (`math`, `random`, `datetime`, `uuid`, `time`)

---

## Project Structure

```text
Multi-Utility-Toolkit/
├── file.py          # Main menu-driven program
├── file_helper.py   # Custom module for file handling operations
└── README.md        # Project documentation
```

---

## How to Run

1. Clone or download this repository to your local machine.
2. Make sure both `file.py` and `file_helper.py` are in the same folder.
3. Open a terminal in that folder and run:
   ```bash
   python file.py
   ```

---

## AI Usage Disclosure

The core logic, menu structure, and modular design of this project were developed by me as part of my Python learning practice. AI tools were used minimally as a learning aid—specifically to verify `datetime` formatting syntax, structure the custom module imports, and refine code readability.
