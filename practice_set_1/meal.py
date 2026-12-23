def main():
    x = input("What time is it? ")
    time = convert(x)
    if 7<= time <= 8 :
        print("Breakfast Time")
    elif 12<= time <= 13 :
        print("Lunch Time")
    elif 18 <= time <= 19 :
        print("Dinner Time")

def convert(n):
    h , m  = n.split(":")
    h= int(h)
    m= int(m)
    m = m/60
    return(h+m)

main()
