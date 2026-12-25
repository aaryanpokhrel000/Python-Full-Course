#List are mutable and can be changed after creation
list = ["Aaryan", 1, True, 0.99]
print(type(list))
print()

#Tuples are immutable and cannot be changed after creation
tuple =("Aaryan", 1, True, 0.99)
print(type(tuple))
print()

#Example for list
print("List")
list[0] = "John"  # changing the first element of the list
print(list)
print()

#Example for tuple
print("Tuple")
# tuple[0] = "John"  # This would raise an error since tuples are immutable
print(tuple)
print()

#In Conclusion
print("""In Conclusion:
        List are mutable and can be changed after creation
        Strings and Tuples are immutable and cannot be changed after creation""")