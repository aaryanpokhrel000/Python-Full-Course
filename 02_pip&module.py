# Before importing anything we have to install the module using pip command in terminal
# py -m pip install pyjokes in terminal where -m means module and pyjokes is the module name which we want to install
import pyjokes

print("Printing Jokes")
joke = pyjokes.get_joke()
print(joke)