# Output: NameError: name 'lang' is not defined
# The variable "lang" is in local scope because it is defined inside the function "local" and is not accessible outside of it.
def local():
    lang = "Python"
    print(lang)
local()

# Output: Suyash
# The variable "name" is in global scope because it is defined outside of any function and is accessible throughout the entire script.
name = "Suyash"
def test():
    print(name)
test()



