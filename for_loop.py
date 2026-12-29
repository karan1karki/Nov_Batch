'''
for loop is working totally through a sequence
no infinite loop will be working here
because in the for loop the position of starting or ending will be defined
'''
# range will be start from 0
# for i in range(1,6):
#     print(i)

# for loop from the list
# list_of_names = ["bikranm", "mikesh","pragya","yp"]
# for name in list_of_names :
#     print(name)

# for number, name in enumerate(list_of_names, 1):
#     print(number, name)

'''
*
**
***
****
*****
'''
'''
range will catch 3 values they are
start
stop
step
where as if you input only one value then by default it will move to stop and the
start will be default to 0 and step will default 1
if you give 2 values on the range then it will count as start and stop but by default
values of step will be 1 only
'''
for i in range(5,0,-1):
    # print(i)
    print("*"*i)
'''
    *
   **
  ***
 ****
*****   
'''
for i in range(1,6):
    print(" "*(5-i), "*"*i)
print("\n")
for i in range(5,0,-1):
    print(" "*(5-i), "*"*i)
'''
*****
*   *
*   *
*   *
*****
'''
row = 5
col = 5
for i in range(row):
    for j in range(col):
        if i == row-1 or i == 0 or j == 0 or j == col-1:
            print("*", end=(""))
        else:
            print(" ", end=(""))
    print()

