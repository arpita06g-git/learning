camel = input("Camelcase: ")
snake = ""
for i in camel:
    if i.isupper():
        snake += "_"
        snake += i.lower()
    else:
        snake += i
print("snake_case:", snake)