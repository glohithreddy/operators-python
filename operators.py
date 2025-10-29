

# --- 1. Arithmetic Operators ---

print("--- 1. Arithmetic Operators ---")
a = 10
b = 3

print("a + b = " + str(a + b))    # Addition
print("a - b = " + str(a - b))    # Subtraction
print("a * b = " + str(a * b))    # Multiplication
print("a / b = " + str(a / b))    # Division (returns a float)
print("a // b = " + str(a // b))  # Floor Division (returns an integer)
print("a % b = " + str(a % b))    # Modulus (returns the remainder)
print("a ** b = " + str(a ** b))  # Exponentiation (a to the power of b)
print("")

# --- 2. Comparison Operators ---

print("--- 2. Comparison Operators ---")
x = 5
y = 12

print("x == y: " + str(x == y))  # Equal to
print("x != y: " + str(x != y))  # Not equal to
print("x > y: " + str(x > y))    # Greater than
print("x < y: " + str(x < y))    # Less than
print("x >= y: " + str(x >= y))  # Greater than or equal to
print("x <= y: " + str(x <= y))  # Less than or equal to
print("")

# --- 3. Logical Operators ---

print("--- 3. Logical Operators ---")
p = True
q = False

print("p and q: " + str(p and q))  # Returns True if both statements are True
print("p or q: " + str(p or q))    # Returns True if at least one statement is True
print("not p: " + str(not p))      # Reverses the logical state
print("")

# --- 4. Assignment Operators ---

print("--- 4. Assignment Operators ---")
c = 15
print("Initial value of c: " + str(c))

c += 5  # c = c + 5
print("c += 5  -> " + str(c))

c -= 3  # c = c - 3
print("c -= 3  -> " + str(c))

c *= 2  # c = c * 2
print("c *= 2  -> " + str(c))

c /= 4  # c = c / 4
print("c /= 4  -> " + str(c))
print("")

# --- 5. Bitwise Operators ---

print("--- 5. Bitwise Operators ---")
d = 10  # Binary: 1010
e = 4   # Binary: 0100

print("d & e (AND): " + str(d & e))  # Bitwise AND
print("d | e (OR): " + str(d | e))   # Bitwise OR
print("d ^ e (XOR): " + str(d ^ e))  # Bitwise XOR
print("~d (NOT): " + str(~d))        # Bitwise NOT (one's complement)
print("d << 2 (Left Shift): " + str(d << 2))   # Left shift
print("d >> 2 (Right Shift): " + str(d >> 2))  # Right shift
