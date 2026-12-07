# 🐞 AI Code Debugger

## Project Overview
AI Code Debugger is a Python-based debugging assistant built using Streamlit.

It helps users identify Python programming errors and understand why they occur.

## Features

- Python Syntax Error Detection
- Runtime Error Detection
- Error Explanation
- Error Line Number Identification
- Suggested Error Solutions
- Basic Corrected Code Suggestions
- Interactive Streamlit Interface

## Technologies Used

- Python
- Streamlit
- AST
- Traceback

## Project Structure

```text
AI_Code_Debugger/
│
├── app.py
├── debugger.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder.

```bash
cd AI_Code_Debugger
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Run the application.

```bash
streamlit run app.py
```

## Example

Input:

```python
a = 10
b = 0
c = a / b
print(c)
```

Expected debugging information:

- Error: ZeroDivisionError
- Line Number: 3
- Reason: Division by zero is not allowed.
- Suggested Solution: Check whether the denominator is zero.
- Corrected Code: Basic correction suggestion.

## Future Improvements

- Logical Error Detection
- AI-Based Code Explanation
- Automatic Error Correction
- Support for More Programming Languages
- Line-by-Line Code Explanation

## Developer

Developed as a Python programming project.