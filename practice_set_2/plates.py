def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

#count = 0
def is_valid(s):
    if not s[0:2].isalpha() :
        return False
        #count += 1
    if 6 < len(s) or len(s) < 2 :
        return False
        #count += 1
    for i in range(len(s)):
        if s[i].isdigit() :
            if not ( s[i:len(s)].isdigit() ) or s[i] == "0":
                return False
                #count +=1
                #break
    if not s.isalnum() :
        return False

    return True


    
main()
