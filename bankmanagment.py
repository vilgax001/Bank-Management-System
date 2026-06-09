import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.load(fs)
        else:
            print("No such file exists. A new file will be created.")
    except Exception as err:
        print(f"An exception occurred: {err}")

    @classmethod
    def update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def accountgenerate(cls):
        alpha = random.choices(string.ascii_uppercase, k=3)
        nums = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)

        account_id = alpha + nums + spchar
        random.shuffle(account_id)

        return "".join(account_id)

    def Createaccount(self):
        info = {
            "name": input("Please tell your name: "),
            "age": int(input("Tell your age: ")),
            "email": input("Write your email: "),
            "pin": int(input("Tell your 4-digit pin: ")),
            "accountNo": Bank.accountgenerate(),
            "balance": 0
        }

        if info["age"] < 18:
            print("Sorry, you must be at least 18 years old.")
            return

        if len(str(info["pin"])) != 4:
            print("PIN must be exactly 4 digits.")
            return

        Bank.data.append(info)
        Bank.update()

        print("\nAccount created successfully!")
        print("Please note your account details:\n")

        for key, value in info.items():
            print(f"{key}: {value}")

    def depositmoney(self):
        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i["accountNo"] == accnumber and i["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        amount = int(input("How much do you want to deposit? "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        if amount > 10000:
            print("You can deposit a maximum of 10000 at a time.")
            return

        userdata[0]["balance"] += amount

        Bank.update()

        print("Amount deposited successfully.")
        print("Updated Balance:", userdata[0]["balance"])

    def withdrawmoney(self):
        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i["accountNo"] == accnumber and i["pin"] == pin
        ]

        if not userdata:
            print("Account not found.")
            return

        amount = int(input("How much do you want to withdraw? "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        if amount > 10000:
            print("You can withdraw a maximum of 10000 at a time.")
            return

        userdata[0]["balance"] -= amount

        Bank.update()

        print("Amount withdrew successfully.")
        print("Updated Balance:", userdata[0]["balance"])
    def showdetails(self):
     accnumber = input("Enter account number: ")
     pin = int(input("Enter PIN: "))

     userdata = [
         i for i in Bank.data
        if i["accountNo"] == accnumber and i["pin"] == pin
    ]

     print(userdata)
    def updatedetails(self):
     accnumber = input("Enter account number: ")
     pin = int(input("Enter PIN: "))

     userdata = [
        i for i in Bank.data
        if i["accountNo"] == accnumber and i["pin"] == pin
    ]

     if not userdata:
        print("No such user found")
        return

     print("You cannot change age, account number, or balance")
     print("Fill the details to change or press Enter to keep existing values")

     newdata = {
        "name": input("Please tell the new name or press Enter: "),
        "email": input("Please tell your new email or press Enter: "),
        "pin": input("Enter new PIN or press Enter: ")
    }

     if newdata["name"] == "":
        newdata["name"] = userdata[0]["name"]

     if newdata["email"] == "":
        newdata["email"] = userdata[0]["email"]

     if newdata["pin"] == "":
        newdata["pin"] = userdata[0]["pin"]
     else:
        newdata["pin"] = int(newdata["pin"])

    # Preserve uneditable fields
     newdata["age"] = userdata[0]["age"]
     newdata["accountNo"] = userdata[0]["accountNo"]
     newdata["balance"] = userdata[0]["balance"]

     for key in newdata:
        userdata[0][key] = newdata[key]

     Bank.update()

     print("Details updated successfully")
    def deleteaccount(self):
        accnumber = input("Enter account number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i["accountNo"] == accnumber and i["pin"] == pin
        ]
        if userdata==False:
         print("sorry no such data exist")
        else:
            check=input("press y if you actually want to delete the account or press n ")
            if check=="n" or check=="N":
                print("bypassed")
            else:
                index=Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully")
                Bank.update()
user = Bank()


print("1. Create Account")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. View Details")
print("5. Update Details")
print("6. Delete Account")

check = int(input("Tell your response: "))

if check == 1:
    user.Createaccount()

if check == 2:
    user.depositmoney()

if check==3:
    user.withdrawmoney()
if  check==4:
    user.showdetails()
    
if check==5:
    user.updatedetails()
if check==6:
    user.deleteaccount()