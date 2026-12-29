'''
    *   
   *  *
  *******
 *       *
*         *
'''
num = 7
for i in range(num):
    for j in range(2*num-1):
        if j == num-1-i or j == num-1+i or(i == num-1 ):
            print("*", end="")
        else:
            print(" ", end="")
    print()
'''
******
*     *
*     *
******
*     *
*     *
******
'''
print("\n")
for i in range(num):
    for j in range(num):
        if j == 0 or (i == 0 or i == num//2 or i == num-1) and j<num-1 \
            or(j==num-1 and i != 0 and i != num//2 and i !=num-1):
            print("*", end="")
        else:
            print(" ", end="")
    print()
print("\n")
for i in range(num):
    for j in range(num):
        if i == num-1 or i == 0 or j == 0 :
            print("*", end=(""))
        else:
            print(" ", end=(""))
    print()

'''
  *
 **
* *
  *
  *
*****
'''
n = 7
for i in range(n):
    for j in range(n):
        if (i == n -1)\
            or(j==3 or j == n-4-i):
            print("*", end="")
        else:
            print(" ", end="")
    print()

'''
 ******
 *    *
      *
 ***** 
 *
 *
 *******
'''
print("\n")
for i in range(n):
    for j in range(n):
        if (i==0 or i == n-1 or i == n-4) or((j== 0 and i>3) or (j == n-1 and i<3)):
            print(".", end="")
        else:
            print(" ", end="")
    print()