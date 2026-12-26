""" Ask the student to enter the marks obtained in 5 subject and check 
   whether the student is pass or fail. The student is considered pass if he/she gets
   at least 35% marks in each subject and an overall average of at least 40%. """

m1 = int(input("Enter marks obtained in English: "))
m2 = int(input("Enter marks obtained in Mathematics: "))  
m3 = int(input("Enter marks obtained in Science: "))
m4 = int(input("Enter marks obtained in Social Studies: "))
m5 = int(input("Enter marks obtained in Nepali: ")) 
print()


if (m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35):
    percentage = (m1 + m2 + m3 + m4 + m5) / 5
    if percentage >= 40:
        print(f"Congratulations! You have passed with {percentage}%.")
    else:
        print(f"Sorry, you have failed due to low overall average and {percentage}%.")
else:
    print("Sorry, you have failed due to low marks in one or more subjects.")