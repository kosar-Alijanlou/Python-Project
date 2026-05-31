stored_pass = "1234"
entered_pass = input('inter your password: ')

#stored_pass = 1234
#entered_pass = int(input('inter your password: '))

while entered_pass != stored_pass :
    print("wrong! please try again!")
    entered_pass = input('inter your password: ')

print("correct! logged in successfully")