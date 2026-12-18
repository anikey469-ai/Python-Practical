# Build a modular scientific calculator supporting arithmetic,
# power, square root, logarithm, and trigonometric operations
# using the math module. Implement comprehensive try-
# except-else-finally blocks handling ValueError,
# ZeroDivisionError, OverflowError, and a custom
# exception (e.g., NegativeSqrtError). Maintain an in-
# memory dictionary/list history of valid calculations and print
# an audit status in finally.



import math
history = []
class NegativeSqrtError(Exception):
    pass
def calculate(ch, a, b=None):
    if ch == 1:
        return a + b
    elif ch == 2:
        return a - b
    elif ch == 3:
        return a * b
    elif ch == 4:
        return a / b
    elif ch == 5:
        return math.pow(a, b)
    elif ch == 6:
        if a < 0:
            raise NegativeSqrtError("Negative number!")
        return math.sqrt(a)
    elif ch == 7:
        return math.log(a)
    elif ch == 8:
        return math.sin(math.radians(a))
    elif ch == 9:
        return math.cos(math.radians(a))
    elif ch == 10:
        return math.tan(math.radians(a))


while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1.Add  2.Subtract  3.Multiply  4.Divide")
    print("5.Power  6.Sqrt  7.Log  8.Sin  9.Cos  10.Tan")
    print("11.History  12.Exit")

    try:
        ch = int(input("Enter choice: "))
        if ch == 12:
            break

        if ch == 11:
            print("History:", history)
            continue

        if ch not in range(1, 11):
            raise ValueError("Invalid choice!")

        a = float(input("Enter first number: "))

        if ch in [1, 2, 3, 4, 5]:
            b = float(input("Enter second number: "))
        else:
            b = None

        if ch == 4 and b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")

        if ch == 7 and a <= 0:
            raise ValueError("Log requires positive number!")

        result = calculate(ch, a, b)

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError as e:
        print("Division Error:", e)

    except OverflowError:
        print("Number too large!")

    except NegativeSqrtError as e:
        print("Square Root Error:", e)

    else:
        print("Result:", result)
        history.append({
            "choice": ch,
            "input": (a, b),
            "result": result
        })
        print("Calculation successful!")

    finally:
        print("Audit Status: Calculation Attempt Completed")

print("\nFinal History:", history)
print("Calculator Closed!")
