import json


def greet_user():
    try:
        with open("username.json", "r", encoding="utf-8") as file:
            username = json.load(file)
    except FileNotFoundError:
        username = input("Enter your name: ").strip()
        while not username:
            username = input("Please enter a nonempty name: ").strip()
        with open("username.json", "w", encoding="utf-8") as file:
            json.dump(username, file, ensure_ascii=False)
        print(f"Welcome to Sports, {username}!")
    else:
        print(f"Welcome back to Sports, {username}!")


greet_user()
greet_user()
