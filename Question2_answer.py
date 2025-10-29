import Question2_module
n=[10, 20, 30, 40, 50]

mean = Question2_module.calculate_mean(n)
median = Question2_module.calculate_median(n)
range_ = Question2_module.calculate_range(n)
total = Question2_module.calculate_sum(n)

print("Mean:", (mean))
print("Median:", median)
print("Range:", range_)
print("Sum:", total)