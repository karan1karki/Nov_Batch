'''
List -> Array => data store with changeable, []
tuple => Data store but change hudaina paxi, () -> Permanent Store -> Fixed Deposite
set => Formula, Stored data cannot be changed. {}, duplicate value remove 
dictionary => key, value store. {}, multiple data type will be store in a same dictionary
'''

names=("karan","ram","sita","gita","rita","hita")
print(type(names))

set_A = {1,2,3,4,8}
set_B = {5,6,7,8}
set_C = set_A | set_B
print(set_C)

list_A = [1,2,3,4,5,6]
print(list_A)
list_A.append("Karan") # Adding the items at the end
print(list_A)
list_A.insert(0,0) # Inserting in specific places
print(list_A)
list_A.index(1,0,9) # Indexing the value and returning into the specific position
print(list_A)
list_A[7] = 9 # Updating the list with their specific index/Position
list_A[1] = 13
print(list_A)
list_A.remove(9) # Removing an items from the list using value
print(list_A)
list_A.pop(1) # Removing an itmes from the list using index
print(list_A)

list_B = ["karan","ram","sita","gita","rita","hita"]
print(list_B)

# Int and str cannot be concated

dictionary = {
    "Name" : "Karan",
    "id" : 1,
    "is_active" : True,
}
print(dictionary)
dictionary["Height"] = 16 # Adding key and value in the dictionary
print(dictionary)
dictionary["Height"] = 84 # updating the value in the dictionary
print(dictionary)
dictionary.pop("is_active") # removing the key and value from the dictionary
print(dictionary)