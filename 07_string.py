name = "Aaryan"
print(name[0])  # prints the first character of the string
print(name[1])  # prints the second character of the string
print(name[2])  # prints the third character of the string
print(name[3])  # prints the fourth character of the string
print(name[4])  # prints the fifth character of the string
print(name[5])  # prints the sixth character of the string 
print()
print(name[-1])  # prints the last character of the string
print(name[-2])  # prints the second last character of the string
print(name[-3])  # prints the third last character of the string    
print(name[-4])  # prints the fourth last character of the string
print(name[-5])  # prints the fifth last character of the string
print(name[-6])  # prints the sixth last character of the string
print()
length = len(name)  # calculates the length of the string
print("The length of the string is:", length)  # prints the length of the string
print(name.endswith("an"))  # checks if the string ends with "an" and returns True or False
print(name.startswith("A"))  # checks if the string starts with "A" and returns True or False
print()
choose = name[0:3]  # slicing the string from index 0 to 2 (3 is not included)
print("The sliced string is:", choose)  # prints the sliced string
print()
c1= name[0:]
c2= name[:]
print(c1)  # prints the string from index 0 to the end
print(c2)  # prints the whole string
print() 