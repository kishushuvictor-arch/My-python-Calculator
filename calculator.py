import math


def cot(value):
    """Return the cotangent of an angle in radians."""
    sine = math.sin(value)
    if math.isclose(sine, 0.0, abs_tol=1e-12):
        raise ZeroDivisionError("cotangent is undefined at multiples of pi")
    return math.cos(value) / sine


def sec(value):
    """Return the secant of an angle in radians."""
    cosine = math.cos(value)
    if math.isclose(cosine, 0.0, abs_tol=1e-12):
        raise ZeroDivisionError("secant is undefined at odd multiples of pi/2")
    return 1.0 / cosine


functions = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "cot": cot,
    "sec": sec,
    "log": math.log10,
    "fact": math.factorial,
    "exp": math.exp,
}

binary_functions = {
    "+": lambda left, right: left + right,
    "-": lambda left, right: left - right,
    "*": lambda left, right: left * right,
    "/": lambda left, right: left / right,
    "**": lambda left, right: left**right,
    "%": lambda left, right: left % right,
    "//": lambda left, right: left // right,
}

value_1 = float(input("Enter a value: "))
operation = input(
    "Enter operation (+, -, *, /, **, %, //, sqrt, sin, cos, tan, "
    "cot, sec, log, fact, exp): "
).strip().lower()

if operation in functions:
    if operation == "fact":
        if not value_1.is_integer() or value_1 < 0:
            print("Error: factorial requires a non-negative integer")
        else:
            print(f"Total: {functions[operation](int(value_1))}")
    else:
        try:
            print(f"Total: {functions[operation](value_1)}")
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print(f"Error: {error}")
elif operation in binary_functions:
    value_2 = float(input("Enter the second value: "))
    try:
        print(f"Total: {binary_functions[operation](value_1, value_2)}")
    except (ValueError, ZeroDivisionError, OverflowError) as error:
        print(f"Error: {error}")
else:
    print("Error: undefined operation")

