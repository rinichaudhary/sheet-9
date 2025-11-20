def pythagoras(a, b):
    return square(a) + square(b)
def square(x):
    return x * x
c2 = pythagoras(3, 4)
print("c2 = ", c2)
# The error in the original code is due to the fact that the function `square` is called before it is defined.
# To correct this, we need to define the `square` function before it is called within the `pythagoras` function.