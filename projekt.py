import random

username = ""
password = ""
saved_username = ""
money_player = 0
guest_answer = ""
account_money = 0
login_status = ""


def create_username():
    global username

    username = input("username: ")

    while True:
        if len(username) > 4:
            print("too long")
            username = input("reenter username: ")
        else:
            break


def create_password():
    global password

    password = input("password: ")

    while True:
        if len(password) > 4:
            print("too long")
            password = input("password: ")
        else:
            break

    password1 = input("confirm password: ")

    while password != password1:
        print("doesn't match")
        password = input("reenter password: ")

        while len(password) > 4:
            print("too long")
            password = input("reenter password: ")

        password1 = input("confirm password: ")


def login():
    global saved_username
    global account_money
    global guest_answer
    global login_status

    username_input = input("username: ")
    password_input = input("password: ")

    try:
        with open("userlist.txt", "r") as file:
            users = file.readlines()

    except FileNotFoundError:
        print("No users found!")
        return

    for user in users:
        saved_data = user.strip().split(";")

        if len(saved_data) != 3:
            continue

        saved_username_file, saved_password, saved_points = saved_data

        if username_input == saved_username_file and password_input == saved_password:
            saved_username = saved_username_file
            account_money = int(saved_points)
            login_status = "successful"

            print("Login successful!")
            print(f"Hello {saved_username}")
            return

    print("Wrong username or password!")
    guest_answer = input("Wanna play as a guest? [y/n]: ")


def checking_maximum_of_users():
    global username
    global password

    try:
        with open("userlist.txt", "r") as file:
            users = file.readlines()

    except FileNotFoundError:
        users = []

    if len(users) >= 5:
        print("Maximum number of users reached!")

    else:
        create_username()
        create_password()

        user = f"{username};{password};100\n"

        with open("userlist.txt", "a") as file:
            file.write(user)

        print("User created!")
        print("Log now in to your account!")
        login()


def login_register():
    answer = input("Do you want to log in or to register?: ")

    if answer == "register":
        checking_maximum_of_users()

    elif answer == "log in" or answer == "login":
        login()

    else:
        print("Invalid answer!")


def money():
    global money_player
    global guest_answer
    global login_status
    global account_money

    if guest_answer == "y":
        money_player = 100
        print(f"Your money: {money_player}")

    elif login_status == "successful":
        print(f"Your money: {account_money}")


def bet_player():
    global login_status
    global money_player
    global guest_answer
    global account_money

    if guest_answer == "y":
        current_money = money_player

    elif login_status == "successful":
        current_money = account_money

    else:
        print("You are not logged in!")
        return

    try:
        bet_amount = int(input("How much do you wanna bet?: "))

        if bet_amount <= 0:
            print("Bet must be higher than 0!")
            return

        if bet_amount > current_money:
            print("Not enough money!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    if guest_answer == "y":
        money_player -= bet_amount
        print(f"Remaining money: {money_player}")

    elif login_status == "successful":
        account_money -= bet_amount

        with open("userlist.txt", "r") as file:
            users = file.readlines()

        for i in range(len(users)):
            data = users[i].strip().split(";")

            if len(data) == 3 and data[0] == saved_username:
                data[2] = str(account_money)
                users[i] = ";".join(data) + "\n"

        with open("userlist.txt", "w") as file:
            file.writelines(users)

        print(f"Remaining money: {account_money}")


def cards():
    cards_variable = [
        "2 Hearts", "3 Hearts", "4 Hearts", "5 Hearts",
        "6 Hearts", "7 Hearts", "8 Hearts", "9 Hearts",
        "10 Hearts", "J Hearts", "Q Hearts", "K Hearts", "A Hearts",

        "2 Diamonds", "3 Diamonds", "4 Diamonds", "5 Diamonds",
        "6 Diamonds", "7 Diamonds", "8 Diamonds", "9 Diamonds",
        "10 Diamonds", "J Diamonds", "Q Diamonds", "K Diamonds", "A Diamonds",

        "2 Clubs", "3 Clubs", "4 Clubs", "5 Clubs",
        "6 Clubs", "7 Clubs", "8 Clubs", "9 Clubs",
        "10 Clubs", "J Clubs", "Q Clubs", "K Clubs", "A Clubs",

        "2 Spades", "3 Spades", "4 Spades", "5 Spades",
        "6 Spades", "7 Spades", "8 Spades", "9 Spades",
        "10 Spades", "J Spades", "Q Spades", "K Spades", "A Spades"
    ]

    random.shuffle(cards_variable)

    playercards = [cards_variable.pop(), cards_variable.pop()]

    while True:
        print(f"Your cards: {playercards}")

        player_points = cards_evaluating(playercards)
        print(f"Your points: {player_points}")

        if player_points > 21:
            print("Bust! You lost!")
            return

        stay_hit_answer = input("Stay or hit? ")

        if stay_hit_answer == "stay":
            break

        elif stay_hit_answer == "hit":
            playercards.append(cards_variable.pop())

        else:
            print("Invalid answer!")

    bank_points = bank(cards_variable)

    if bank_points > 21:
        print("Bank bust! You won!")
    elif player_points > bank_points:
        print("You won!")
    elif player_points < bank_points:
        print("Bank wins!")
    else:
        print("Draw!")


def cards_evaluating(playercards):
    points = 0
    aces = 0

    for card in playercards:
        value, suit = card.split()

        if value in ["J", "Q", "K"]:
            points += 10

        elif value == "A":
            points += 11
            aces += 1

        else:
            points += int(value)

    while points > 21 and aces > 0:
        points -= 10
        aces -= 1

    return points


def bank(cards_variable):
    bankcards = [cards_variable.pop(), cards_variable.pop()]

    while True:
        points = cards_evaluating(bankcards)

        if points >= 17:
            break

        bankcards.append(cards_variable.pop())

    print(f"Bank cards: {bankcards}")
    print(f"Bank points: {points}")

    return points


login_register()
money()
bet_player()

if (guest_answer != "") or ((guest_answer == "") and (login_status == "successful")):
    cards()

with open("userlist.txt", "r") as file:
    print(file.readlines())

 #hallo 
 #ja hat funktioniert