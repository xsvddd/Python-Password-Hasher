from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import json

ph = PasswordHasher()

login = input("Input your login: ")
password = input("Input your password: ")

option = input("What operation do you want to choose? (Login / Create Account): ")

if option.lower() == "create account":
    with open("database.json", "r") as f:
        uzytkownicy = json.load(f)

    if login in uzytkownicy:
        print("User already exists!")
    else:
        uzytkownicy[login] = {'password':ph.hash(password)}

        with open("database.json", "w") as f:
            json.dump(uzytkownicy, f,indent=2)

        print("Account created!")
if option.lower() == "login":
    with open("database.json", "r") as f:
        uzytkownicy = json.load(f)
        
    try:
        ph.verify(uzytkownicy[login]['password'], password)
        print("Login successful!")
    except VerifyMismatchError:
        print("Invalid password!")
