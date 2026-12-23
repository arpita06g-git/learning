ans = input("What is the answer to the Great Question of Life, the Universe and Everything? ")
match ans.lower():
    case "42" | "forty two" | "forty-two" :
        print("yes")
    case _:
        print("no")

 