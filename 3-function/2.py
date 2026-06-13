#odd or even number
entered_number= int(input("please enter a number : "))

def odd_or_even(x):
    if x%2==0:
        print("your number is even!")
    else:
        print("your number is odd!")

odd_or_even(entered_number)