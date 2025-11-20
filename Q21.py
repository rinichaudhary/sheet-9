numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
specific_number = 4
squared_numbers = list(map(lambda x: x**2, numbers))
filtered_numbers = list(filter(lambda x: x % specific_number == 0, squared_numbers))
print(filtered_numbers)
# The code defines a list of integers from 1 to 10 and a specific number (4). It first uses the map() function along with a lambda function to compute the square of each integer in the list. The squared values are stored in the variable squared_numbers. Then, it uses the filter() function with another lambda function to retain only those squared numbers that are multiples of the specific number (4). The filtered values are stored in the variable filtered_numbers, which is then printed.
