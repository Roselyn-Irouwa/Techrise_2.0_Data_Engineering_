# Global variable
counter = 0

def increment_counter():
    """Increments the global counter by 1."""
    global counter
    counter += 1

def get_counter():
    """Returns the current value of the counter."""
    return counter

def reset_counter():
    """Resets the global counter to 0."""
    global counter
    counter = 0

for _ in range(5):
    increment_counter()

print("Counter after 5 increments:", get_counter())

reset_counter()
print("Counter after reset:", get_counter())