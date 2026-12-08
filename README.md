# Number Collector and Calculator

A simple Python project that collects numbers, performs arithmetic operations, and explores different ways of building command-line applications.

This project started as a basic interactive calculator and was later adapted to use different Python CLI tools and libraries.

## Features

- Collect multiple numbers.
- Perform basic arithmetic operations.
- Addition, subtraction, multiplication, and division.
- Exponentiation and modulus.
- Square root and cube calculations.
- Input validation and error handling.
- Modular code structure using separate Python files.

## Project Versions

This repository contains five versions of the same project:

| Version | Description |
|---|---|
| Original | Interactive calculator using `input()` |
| Sys | Command-line arguments using `sys.argv` |
| Argparse | Command-line argument parsing using `argparse` |
| Click | Command-line interface using Click |
| Typer | Command-line interface using Typer and Python type hints |

## Project Structure

```text
Number-Collector-and-Calculator/
│
├── Original/
│   ├── app.py
│   ├── calc.py
│   ├── io_utilities.py
│   └── design.py
│
├── Sys/
│   ├── app.py
│   ├── calc.py
│   ├── io_utilities.py
│   └── design.py
│
├── Argparse/
│   ├── app.py
│   ├── calc.py
│   ├── io_utilities.py
│   └── design.py
│
├── Click/
│   ├── app.py
│   ├── calc.py
│   ├── io_utilities.py
│   └── design.py
│
└── Typer/
    ├── app.py
    ├── calc.py
    ├── io_utilities.py
    └── design.py
```

## Requirements

- Python 3.10 or newer.
- Click for the Click version.
- Typer for the Typer version.

Install the external libraries:

```bash
pip install click typer
```

`sys` and `argparse` are included in Python and require no additional installation.

## Usage

### Original Version

Run the program normally:

```bash
python app.py
```

Follow the instructions displayed in the terminal.

### Sys, Argparse, Click and Typer Versions

Examples:

```bash
python app.py + 10 5
python app.py - 10 5
python app.py "*" 10 5
python app.py / 10 5
python app.py ** 2 3
python app.py % 10 3
python app.py sqrt 25
python app.py cube 3
python app.py collect 10 20 30
```

For the CLI versions, you can also view the available arguments using:

```bash
python app.py --help
```

## What I Learned

Through this project, I practiced:

- Python functions and modules.
- Dictionaries and storing functions as values.
- Lists and loops.
- Conditional statements.
- Exception handling with `try`, `except`, and `raise`.
- Type checking with `isinstance()`.
- Working with command-line arguments.
- Using `sys.argv` and `argparse`.
- Building CLIs with Click and Typer.
- Organizing code into separate modules.

## Purpose

This project is part of my Python learning journey.

My goal was not only to create a calculator, but also to understand how different Python tools handle command-line input and how the same application can be implemented in different ways.

## Future Improvements

- Add calculation history.
- Improve input validation.
- Support more mathematical operations.
- Explore more advanced Python CLI features.
- Improve the overall project structure.

---

**Language:** Python

**Project Type:** Learning / CLI Application
