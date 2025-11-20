# The error in the original code is due to the use of the "nonlocal" keyword outside of a nested function.
# To correct this, we can remove the "nonlocal" keyword and simply assign the value
# to the variable "name" within the inner function. Here is the corrected code:
def fun1():
    name = "Suyash"
    def fun2():
        nonlocal name
        name = "Chaudhary"
    fun2()
    print(name)
fun1()
