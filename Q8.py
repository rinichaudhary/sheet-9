name = "Suyash"
print(name)
def fun():
    global name
    print(name)
    name = "Chaudhary"
    lang = "Python"
    print(lang)
fun()
print(name)
# The error in the original code is due to the use of the variable "name" before it is assigned a value within the function "fun".
# To correct this, we can declare "name" as a global variable inside the function using the "global" keyword.
