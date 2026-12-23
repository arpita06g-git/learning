greet = input("Greeting: ")
greet1 = greet.strip().lower()

if greet1.startswith("hello") :
    print("$0")
elif greet1.startswith("h"):
    print("$20")
else:
    print("$100")
