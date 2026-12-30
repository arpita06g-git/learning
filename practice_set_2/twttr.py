word = input("Input ")
word1 =""
for i in word:
    if i.lower() not in "aeiou" :
        word1 += i
print("Output", word1)