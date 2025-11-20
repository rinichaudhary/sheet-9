def local():
    lang = "Python"
    print(lang)
local()
# The error in the original code is that the variable "lang" is defined inside the function "test" and is not accessible outside of it.
# To correct this, we can either print "lang" inside the function or return it from the function and print it outside.
# In the corrected code above, we print "lang" inside the function "local", which resolves the scope issue.
