numbers = list(map(int, input().split()))
ans = list(filter(lambda x: x > 60, numbers))
print(ans)
# The code takes a list of integers as input, filters out the numbers greater than 60 using the filter() function with a lambda function, and stores the filtered values in the variable ans. Finally, it prints the ans list.

