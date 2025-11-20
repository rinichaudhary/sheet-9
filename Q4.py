# Output: NameError: name 'lang' is not defined
# The variable "lang" is in local scope because it is defined inside the function "local" and is not accessible outside of it.
def local():
    lang = "Python"
    print(lang)
local()
