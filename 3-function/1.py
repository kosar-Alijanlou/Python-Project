#counting lower and uppercase letters in string
entered_name = input("please enter your name : ")
def count_vocab(name):
    upper=0
    lower=0
    for x in name:
        if x.isupper():
            upper= upper +1
        elif x.islower():
            lower= lower +1
    print(f"the number of UppreCase letters: {upper}")
    print(f"the number of LowerCase letters: {lower}")

count_vocab(entered_name)

