import json
import random
from datetime import datetime

FILE = "accounts.json"


class Bank:

    @staticmethod
    def load_data():
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []

    @staticmethod
    def save_data(data):
        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)

    @staticmethod
    def generate_account_number():
        data = Bank.load_data()

        while True:
            acc_no = random.randint(100000, 999999)

            if not any(user["accountNo"] == acc_no for user in data):
                return acc_no

    @staticmethod
    def create_account(name, age, email, pin):

        data = Bank.load_data()

        account_no = Bank.generate_account_number()

        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo": account_no,
            "balance": 0,
            "transactions": []
        }

        data.append(user)
        Bank.save_data(data)

        return account_no

    @staticmethod
    def login(account_no, pin):

        data = Bank.load_data()

        for user in data:
            if user["accountNo"] == account_no and user["pin"] == pin:
                return user

        return None

    @staticmethod
    def deposit(account_no, amount):

        data = Bank.load_data()

        for user in data:
            if user["accountNo"] == account_no:
                user["balance"] += amount

                user["transactions"].append({
                    "type": "Deposit",
                    "amount": amount,
                    "time": datetime.now().strftime("%d-%m-%Y %H:%M")
                })

                Bank.save_data(data)
                return True

        return False

    @staticmethod
    def withdraw(account_no, amount):

        data = Bank.load_data()

        for user in data:

            if user["accountNo"] == account_no:

                if user["balance"] < amount:
                    return False

                user["balance"] -= amount

                user["transactions"].append({
                    "type": "Withdraw",
                    "amount": amount,
                    "time": datetime.now().strftime("%d-%m-%Y %H:%M")
                })

                Bank.save_data(data)
                return True

        return False

    @staticmethod
    def delete_account(account_no):

        data = Bank.load_data()

        data = [
            user
            for user in data
            if user["accountNo"] != account_no
        ]

        Bank.save_data(data)

    @staticmethod
    def get_user(account_no):

        data = Bank.load_data()

        for user in data:
            if user["accountNo"] == account_no:
                return user

        return None