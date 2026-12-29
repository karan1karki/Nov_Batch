'''
loop 
while condition:
    block of code
'''
# daily_running = 5
# running = 0
# while running <= daily_running:
#     print("Total running ", running)
#     print("I need to run more rounds", (daily_running - running))
#     print("I need to drink water", running)
#     running += 1 # running = running + 1 

'''
while loop will work through condition bases
But if the condition will be true only then while loop will go on running -> Infinite loop
'''
# while True:
#     print("running")

'''
while loop will work when the condition will be true
if certainly the condition will be false then it will be stop
if any keyboard interpution or certain force exit will be done then also we can stop
'''

# multiplication table 2 - 25
# starting_table = 5
# ending_table = 25
# multiply_start_with = 1
# while starting_table <= ending_table:
#     print(f"-------- Table of {starting_table}---------------")
#     while multiply_start_with <= 10:
#         print(f"{starting_table} x {multiply_start_with} = {starting_table*multiply_start_with}")
#         multiply_start_with += 1
#     starting_table += 1
#     multiply_start_with = 1
#     print("\t", end=("\n"))


#/ -> backward slash
#\ -> forward slash
#\n -> New line/ after one line 
#\t -> tab / 4 space     
number = 0
result = []
while number <= 100:
    if number % 2 == 0 :
        result = number
        print("Even number are:", result)
        number += 5
    else:
        result = number
        print("Odd number are:", result)
        number += 5