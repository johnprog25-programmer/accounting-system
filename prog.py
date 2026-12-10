# Accounting System Project

class UserAccount:
    def __init__(self, name="", age=0, pin=0, authentication=False):
        self.name = name
        self.age = age
        self.pin = pin
        self.authentication = authentication

    def info(self):
        self.name = input("Enter your name: ")
        self.age = int(input("Enter your age: "))
        self.pin = int(input("Set a 4-digit PIN: "))

    def verify_pin(self):
        entered_pin = int(input("Enter your PIN to authenticate: "))
        if entered_pin == self.pin:
            self.authentication = True
            print("Authentication successful.")
        else:
            self.authentication = False
            print("Invalid PIN.")

    def display_info(self):
        if self.authentication:
            print(f"Name: {self.name}, Age: {self.age}, Status: Authenticated")
        else:
            print("Access denied. Please authenticate first.")

# Example usage:
user1 = UserAccount()   # 1. Create the object first
user1.info()            # 2. Collect details via input()
user1.display_info()    # 3. Access denied (not authenticated yet)
user1.verify_pin()      # 4. Ask for PIN and verify
user1.display_info()    # 5. Displays Name and Age