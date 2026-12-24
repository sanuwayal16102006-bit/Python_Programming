#write a program which accepts one character and check whether it is vowel or consonent.
#input: a
#output: Vowel

ch = input("Enter a character:")

if ch.lower() in "aeiou":
    print("Vowel")
else:
    print("consonant")
