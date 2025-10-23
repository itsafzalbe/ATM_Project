import json
import datetime

def card_present(serial: str):
    with open("ATM.json", "r") as file:
        data = json.load(file)
    for key, item in data.items():
        if item["serial"] == serial:
            return True
    print("Bunday karta mavjud emas!")
    return False


def authorize(serial: str):
    with open("ATM.json", "r") as file:
        data = json.load(file)

    count = 0
    while count < 3:
        count += 1
        password = input("Parollingizni kiriting: ")
        for key, item in data.items():
            if item["serial"] == serial and item["password"] == int(password):
                return key, item
    print("Karta bloklandi 3 martadan ko'p urindingiz!")
    return False


def update_card(id: int, d: dict):
    with open("ATM.json", "r") as file:
        data = json.load(file)
    data[f"{id}"] = d
    with open("ATM.json", "w") as file1:
        json.dump(data, file1, indent=4)

def withdraw_money(d: dict):
    amount = int(input("Qancha yechmoqchisiz: "))
    komissiya = int(amount * 0.01)
    total = amount + komissiya

    print(f"Komissiya 1% har qanday karta uchun)")

    if total <= d["balance"]:
        d["balance"] -= total
        print(f"{amount} so'm yechildi.")
    else:
        print("Hisobingizda yetarli mablag' yo'q!")


def deposit_money(d: dict):
    amount = int(input("Qancha pul qo‘shmoqchisiz: "))
    d["balance"] += amount
    print(f"{amount} so‘m qo‘shildi.")

def show_main_menu():
    serial = input("Karta raqamingizni kiriting (16 raqam): ")
    if card_present(serial):
        card_data = authorize(serial)
        card = card_data[1]
        card_id = card_data[0]

        while True:
            user_input = input("\n1. Balansni ko'rish\n 2. Pul yechish\n 3. Pul qo'shish\n 4. Chiqish\n Sizning tanlovingiz: ")
            if user_input == "1":
                print(f"Sizning balansingiz: {card['balance']}")
            elif user_input == "2":
                withdraw_money(card)
            elif user_input == "3":
                deposit_money(card)
            elif user_input == "4":
                update_card(card_id, card)
                break
            update_card(card_id, card)

show_main_menu()