# Day 15: Python Type Errors
# Each error type is triggered inside a try/except to show the message,
# then fixed. The SyntaxError case is wrapped in exec() -- genuinely
# invalid syntax typed directly would fail at parse time, before any
# try/except could run, so exec()'ing it as a string is what makes it
# catchable at all.

# 1. SyntaxError
try:
    exec("print 'hello world'")
except SyntaxError as e:
    print(f"Caught SyntaxError: {e}")
print("Fix output:       ", "hello world")

# 2. NameError
try:
    print(age)
except NameError as e:
    print(f"Caught NameError: {e}")
age = 25
print("Fix output:       ", f"age = {age}")

# 3. IndexError
numbers = [1, 2, 3, 4, 5]
try:
    print(numbers[5])
except IndexError as e:
    print(f"Caught IndexError: {e}")
print("Fix output:       ", f"numbers[4] = {numbers[4]}")

# 4. ModuleNotFoundError
try:
    import maths
except ModuleNotFoundError as e:
    print(f"Caught ModuleNotFoundError: {e}")
import math
print("Fix output:       ", f"Successfully imported '{math.__name__}'")

# 5. AttributeError
try:
    print(math.PI)
except AttributeError as e:
    print(f"Caught AttributeError: {e}")
print("Fix output:       ", f"math.pi = {math.pi}")

# 6. KeyError
user = {"name": "Asabeneh", "country": "Finland"}
try:
    print(user["county"])
except KeyError as e:
    print(f"Caught KeyError: {e}")
print("Fix output:       ", f"user['country'] = {user['country']}")

# 7. TypeError
try:
    print(4 + "3")
except TypeError as e:
    print(f"Caught TypeError: {e}")
print("Fix output:       ", f"4 + int('3') = {4 + int('3')}")

# 8. ImportError
try:
    from math import power
except ImportError as e:
    print(f"Caught ImportError: {e}")
from math import pow
print("Fix output:       ", f"pow(2, 3) = {pow(2, 3)}")

# 9. ValueError
try:
    print(int("12a"))
except ValueError as e:
    print(f"Caught ValueError: {e}")
raw_val = "12a"
clean_val = int(raw_val.rstrip("a"))
print("Fix output:       ", f"int('{raw_val}'.rstrip('a')) = {clean_val}")

# 10. ZeroDivisionError
try:
    print(1 / 0)
except ZeroDivisionError as e:
    print(f"Caught ZeroDivisionError: {e}")
divisor = 0
result = (1 / divisor) if divisor != 0 else "Undefined (cannot divide by zero)"
print("Fix output:       ", result)
