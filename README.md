# Group4_ConvAI_Assignment_1_AK_Savings_Goal_Planner

## Project Overview

A Python-based Conversational AI Savings Goal Planner that helps users achieve financial savings targets. It calculates required monthly contributions based on target amount, current savings, and deadline, supports real-time recalculation when inputs change, tracks savings progress, and provides an interactive chat interface using Streamlit.

## Prerequisites

The Savings Goal Planner application requires the following:

- Python 3.12.7
- pip (Python Package Manager)
- Streamlit 1.68.0
- Pytest 9.2.0 (for unit testing)

## Project Structure

```text
Group4_ConvAI_Assignment_1_AK_Savings_Goal_Planner/
│
├── app.py
├── core.py
├── test_core.py
├── requirements.txt
│
├── README.md
├── ARCHITECTURE_AND_DESIGN.md
├── PROBLEM_DEFINITION_AND_USECASE.md
└── TEST_RESULTS.md
```

## Installation and Dependencies

All required Python dependencies are maintained in the `requirements.txt` file.

### requirements.txt

```txt
streamlit==1.68.0
pytest==9.2.0
```

### Install Dependencies

Navigate to the project directory and execute:

```bash
python -m pip install -r requirements.txt
```

This command automatically installs the required packages.

### Verify Installation

```bash
python --version
python -m streamlit --version
python -m pytest --version
```

**Expected Python Version:** 3.12.7

## Running the Application

Start the Savings Goal Planner application using:

```bash
python -m streamlit run app.py
```

Once the application starts, open the local URL displayed in the terminal to access the interactive Savings Goal Planner.

## Running Unit Tests

Execute the automated unit tests using:

```bash
python -m pytest test_core.py -v
```

The test suite validates:

- Savings goal calculations
- Input validation
- Missing information handling
- Boundary conditions
- Multi-turn conversation management

### Recorded Test Results

| Metric | Result |
|---|---:|
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass Percentage | **100%** |
