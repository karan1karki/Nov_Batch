'''
function -> to maintain a block of code into some kind of container for 
using it when we needed
when I don't want to use function then the python pylancer will understand that 
this function is not working currently so we will not run for now
inside function we use logics 
without function also we can use logic but why we need function
what is the main use of function
'''
def function_name():
    print("Hello the function is working")
'''
this function is working but we haven't called it we need to call the function 
to display the result
'''
# function_name()
# parameter -> parameter is variable inside the function for making logics
def greeting(name):
    return f"Hello {name}"
# greeting("karan")

def sum(a,b):
    return f"Sum = {a+b}"

# sum(b=10, a=50)

'''
parameter -> types variable for making the logic 
arguments -> value given to a parameter

types of argument
positional argument -> calling a parameter name and giving value 
keyboard argument -> without calling an parameter name and giving value sequencially
'''
'''
objects -> object is one type of variable that call function and class only
why the object throws none
we have say function to print
in object we call the function which return the print
we print the object
so they need to print 2 times
result will print 1 times
2 time will be none
so to fix this bug we will tell function to return not to print
'''
my_bill =[ greeting(50) , sum(50,60)]
print(my_bill)

'''
keyboard argument -> {} -> dictionary
argument -> [] -> list
'''
'''
* is used for taking multiple value in same data type as format of list
'''

def multiple_add(*value):
    total = 0
    for num in value:
        total += num
        print(total)
    return total
calculator = multiple_add(10,40,50,100,90,150,120,170,850)
print(calculator)

def data(**data):
    da = {}
    for key, value in data.items():
        d = {key: value}
        print(d)
        # da[d.keys()] = d.values()
    return da

d1 = data(name="karan", age= 35, address="ktm")
print(d1)