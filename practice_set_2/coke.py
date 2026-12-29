due = 50
while due > 0:
    print("Amount due", due)
    coin = int(input("Insert Coin "))
    if coin in [25,10,5]:
        due = due - coin 
print("Change Owed ", -due)
