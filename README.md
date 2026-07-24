# Scientific Calculator

A simple command-line scientific calculator written in Python. It runs in a loop so you can perform multiple calculations without restarting the program.

## Features

- Addition
- Subtraction
- Multiplication
- Division, including a division-by-zero check
- Square root
- Powers (`x^y`)
- Trigonometric functions: sine, cosine, and tangent
- Angle input for trigonometry in degrees
- Exit option

## Requirements

- Python 3

No external packages are required; the program uses Python's built-in `math` module.

## Run the program

1. Save the calculator code in a file named `calculator.py`.
2. Open a terminal in the project folder.
3. Run:

```bash
python calculator.py
```

## Usage

Select an operation from the menu by entering a number from `1` to `8`.

| Choice | Operation | Input |
| --- | --- | --- |
| 1 | Addition | Two numbers |
| 2 | Subtraction | Two numbers |
| 3 | Multiplication | Two numbers |
| 4 | Division | Two numbers |
| 5 | Square root | One number |
| 6 | Power (`x^y`) | Base and exponent |
| 7 | Trigonometry | One angle in degrees |
| 8 | Exit | None |

### Example

```text
=== Scientific Calculator ===
1. Addition
2. Subtraction
...
Enter choice (1-8): 6
Enter your first number: 2
Enter your second number: 8
Result: 2.0 ^ 8.0 = 256.0
```

## Notes

- Trigonometric calculations convert degrees to radians before calling `sin`, `cos`, and `tan`.
- Division by zero displays an error message instead of calculating a result.
- Enter `8` at the menu to end the program.
