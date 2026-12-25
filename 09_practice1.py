name = input("Enter your name: ")
position = input("Enter the position you have applied for: ")
date = input("Enter today's date: ")

letter = """\nDear [Name],
\tCongratulations! You have been selected for the [Position] at [Company].\n
\t\t\t\t\t\t\t\t[date]
\t\t\t\t\t\t\t\tManager of [Company]\n"""

print(letter.replace("[Name]", name).replace("[Position]", position).replace("[Company]", "ABC Corp").replace("[date]", date))