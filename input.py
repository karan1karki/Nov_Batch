'''
assigning a variable and what we need we take the input
'''
# string input
# name = input("Enter your name: ")
# print(name)

# #  integer input
# age = float(input("Enter your age: "))
# print(age)

print(0.1+0.2)
print(0.3+0.4)
print(0.1+0.1)

name = "karan"
address = "KATHMANDU "
text = "Hello welcome to python programming class"
number = [5,9,100,80,74,51,1]
print(name.capitalize())
print(name.upper())
print(address.lower())
print(len(address))
print(address + "".join(name))
print(text.split(' '))
print(sorted(number))
print(name.replace(name,"Ram"))
# method 1 : Using only variable
print(name, address, number)
# method 2 : using string and variable
print("welcome", name, "your home is ", address)
# method 3 : using formatting string 
print(f"welcome {name} your home is {address} and your phone number is {number[2]}")