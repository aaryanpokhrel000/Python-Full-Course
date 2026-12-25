list=["John", 1, True, None, 5.6]

print("Phase 1")
print(list)
print(list[0])  # prints the first element of the list
print(list[1])  # prints the second element of the list 
print(list[2])  # prints the third element of the list
print()

print("Phase 2")
list[0] = "Aaryan"  # unlike strings, lists are mutable
list.append("Hello")  # adds an element to the end of the list
list.insert(2, "World")  # adds an element at the specified index
print(list)
print(list[0])  # prints the first element of the list after modification
print(list[0:3])  # prints the first three elements of the list
print()

print("Phase 3")
list.remove("World")  # removes the specified element from the list
print(list)
print(list.pop(2)) # prints the removed element from the list
list.pop(2)  # removes the last element from the list
print(list)