age = int(input("Please enter your age: "))

if (age > 18):
    print("You are eligible to vote.")
elif (age == 18):
    print("You are eligible to vote, but please remember to register first.")
elif (age <= 0):
    print("Invalid age entered. Please enter a valid age.")
else:
    print("You are not eligible to vote yet. Please wait until you turn 18.")


print()
print("Thank you for using our voting eligibility checker!")