#WAp which accepts one character and checks whether it is vowel or consonant
def CHKchar(ch):
    if ch in "aeiouAEIOU":
        print(ch,"is vowel")
    else:
        print(ch,"is consosnant")

def main():
    print("Enter a character:")
    CHKchar(ch = input())

if __name__ == "__main__":
    main()