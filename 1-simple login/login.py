users = {
    "reza" : "1234",
    "sara" : "4567",
    "koko" : "8910"
}
entered_username = input("please enter your username : ")
entered_password = input("please enter your password : ")

while entered_username not in users or users[entered_username] != entered_password:
    print("your username or password is wrong please try again!😥")
    entered_username = input("please enter your username : ")
    entered_password = input("please enter your password : ")

print("you logged in successfully!!🤩")
