'''
maintaining the error
'''
a = 10
b = 0
# try:
#     c = a/b
#     print(c)
# except ZeroDivisionError as z:
#     raise ZeroDivisionError("Not divided in the value of a with 0")
# finally:
#     # block of code
#     pass
'''
syntax error -> when you type a mistake code
ZeroDivisiblerror -> something divide by zero
Namerror -> when variable are not defined but called
Typerror -> str and int cannot be connected 
valuerror -> we need integer value but user pass string value
Runtimerror -> high time consuming error 
OSerror -> error causing from the libraries or pylancer
exception -> multiple error checking
'''
try:
    age = int(input("Enter your age: "))
except Exception as e :
    raise ("Only supported number value")
finally:
    print(age)