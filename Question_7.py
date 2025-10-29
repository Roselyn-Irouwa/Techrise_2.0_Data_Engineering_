# Write a function is_prime(number) that:

# • Uses a while loop to check if number is prime
# • Returns True if prime, False otherwise
# • A prime number is only divisible by 1 and itself

# Then write find_primes(start, end) that:
# • Finds all prime numbers between start and end
# • Returns them as a list

# Test: find_primes(1, 20) should return [2, 3, 5, 7, 11, 13, 17, 19]

def is_prime(number):
    """Checks if a number is prime using a while loop."""
    if number <= 1:
        return False
    
    divisor = 2
    while divisor < number:
        if number % divisor == 0:
            return False  
        divisor += 1
    return True  


def find_primes(start, end):
    """Finds all prime numbers between start and end."""
    primes = []
    num = start
    while num <= end:
        if is_prime(num):
            primes.append(num)
        num += 1
    return primes
print (find_primes(1, 20))