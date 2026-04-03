import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    # Load data safely
    if Path(database).exists():
        try:
            with open(database) as fs:
                data = json.loads(fs.read() or "[]")
        except:
            data = []

    @classmethod
    def save(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    @staticmethod
    def generate_account():
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    @classmethod
    def find_user(cls, acc, pin):
        for user in cls.data:
            if user['accountNo'] == acc and user['pin'] == pin:
                return user
        return None

    def create_account(self, name, age, email, pin):
        if age < 18:
            return "Must be 18+"

        if not str(pin).isdigit() or len(str(pin)) != 4:
            return "Invalid PIN"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "accountNo": self.generate_account(),
            "balance": 0
        }

        self.data.append(account)
        self.save()
        return account

    def deposit(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if amount <= 0 or amount > 10000:
            return "Invalid amount"

        user['balance'] += amount
        self.save()
        return "Deposit successful"

    def withdraw(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if amount > user['balance']:
            return "Insufficient balance"

        user['balance'] -= amount
        self.save()
        return "Withdrawal successful"

    def get_details(self, acc, pin):
        return self.find_user(acc, pin)

    def delete_account(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        self.data.remove(user)
        self.save()
        return "Account deleted"