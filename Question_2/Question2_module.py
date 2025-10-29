# Create a module with these functions:

# 1. calculate_mean(numbers) - returns average
# 2. calculate_median(numbers) - returns median
# 3. calculate_range(numbers) - returns max - min
# 4. calculate_sum(numbers) - returns sum of all numbers

# Test with: [10, 20, 30, 40, 50]
# Expected: mean=30, median=30, range=40, sum=150

#Calculating mean
def calculate_mean(numbers):
    '''calculates the average'''
    num_sum= sum(numbers)
    num_count= len(numbers)
    average= num_sum/num_count
    return average

#Calculating median
def calculate_median(numbers):
    '''calculates the median'''
    n_count= len(numbers)
    numbers.sort()
    
    if n_count % 2 == 0: #for an even list
        median1 = numbers[n_count//2]
        median2 = numbers[n_count//2-1]
        median = (median1 + median2)/2
    else: 
        median = numbers[n_count//2] #for an odd list
    return median

# Calculating range
def calculate_range(numbers):
        range= max(numbers) - min(numbers)
        return range
    
#Calculating sum
def calculate_sum(numbers):
    num_sum = sum(numbers)
    return num_sum

