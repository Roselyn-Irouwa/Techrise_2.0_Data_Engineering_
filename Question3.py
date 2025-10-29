# Write a function validate_password(password) that checks:

# • At least 8 characters long
# • Contains at least one uppercase letter
# • Contains at least one lowercase letter
# • Contains at least one digit

# Return True if all conditions met, False otherwise.

# Test cases:
# • validate_password('Hello123') should return True
# • validate_password('hello') should return False

def validate_password(password):
    """ To checks if a password meets the required conditions."""
    # Must be at least 8 characters long
    if len(password) < 8:
        return False
    
    # Must contain at least one uppercase letter
    upper = any(ch.isupper() for ch in password)
    
    # Must contain at least one lowercase letter
    lower = any(ch.islower() for ch in password)
    
    # Must contain at least one digit
    digit = any(ch.isdigit() for ch in password)
    
    # Return True only if all conditions are met
    return upper and lower and digit

print(validate_password('Hello123'))
print(validate_password('hello'))   