def convert(str):
    str = str.replace(":(","🙁")
    str = str.replace(":)","🙂")
    return(str)

def main():
    x = input("enter the string ")
    y= convert(x)
    print(y)

main()
