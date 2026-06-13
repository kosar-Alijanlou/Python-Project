#count letters in name
entered_name = input("please enter your full name: ")
entered_name = entered_name.lower()
entered_name = entered_name.replace(" ","")
name_alphabet=[]
for x in entered_name:
    if x not in name_alphabet :
        #print(f" your name has {entered_name.count(x)} {x}")
        name_alphabet.append(x)
        b= entered_name.count(x)
        print("there are ", b, "number of ", x)
