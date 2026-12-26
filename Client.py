class Client:
    def __init__(self, name, fee):
        self.name = name
        self.fee = fee

    def pay(self, amount):
        if amount <= 0 or amount > self.fee:
            print("Invalid amount")
            return
        self.fee -= amount
        print("Payment recorded")

clients = {}

while True:
    choice = input("\n1 Add, 2 Pay, 3 Show, 4 Quit: ")

    if choice == "4":
        break

    try:
        if choice == "1":
            name = input("Name: ")
            fee = int(input("Fee: "))
            if fee <= 0 or name in clients:
                print("Fee must be above 0 and name must be new")
            else:
                clients[name] = Client(name, fee)
                print("Client added")

        elif choice == "2":
            name = input("Name: ")
            clients[name].pay(int(input("Amount: ")))

        elif choice == "3":
            total = 0
            for c in clients.values():
                print(c.name, c.fee)
                total += c.fee
            print("Total due:", total)

        else:
            print("Choose 1 to 4")

    except ValueError:
        print("Please type a whole number")
    except KeyError:
        print("Client not found")