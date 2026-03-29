"""---------------------------------------
               program 5
---------------------------------------"""
"""i fucked big times in the 4th program
so i have to make it a new 
what happened in that it was not an oop program and i forcefully tried to convert it into one
aah i spent hours not realising whats happening """


class Banking:
    def __init__(self):
        self.total_deposit = 0
        self.total_withdraw = 0
        self.balance = 0
        self.transactions = []


    # ok it's at least working now i, didn't know i, was supposed do this by making an object first because i, haven't done it nor have seen it before
    def make_deposit(self):
        print("+"*50)
        wrong = True
        while wrong:
            try:
                amt = int(input("ENTER THE AMT IN INT: ¥"))
                wrong = False
                if amt > 0:
                    self.balance += amt
                    print(f"Deposited:¥{amt}")
                    self.transactions.append(f"Deposited:¥{amt} | Balance: ¥{self.balance}")
                    self.total_deposit += amt

                else:
                    print(f"AMT:¥{amt} is not depositable")
                    print("+" * 50)

            except ValueError:
                print("Enter a valid value")
            except Exception as e:
                print(f"{e}")


    def make_withdraw(self):
        print("-" * 50)
        wrong = True
        while wrong:
            try:
                amt = int(input("ENTER THE AMT IN INT: ¥"))
                wrong = False

                if amt > self.balance:
                    print(f"the balance is not sufficient to withdraw : ¥{amt}")
                else:
                    if amt <= self.balance:
                        if not amt <= 0:
                            self.balance -= amt
                            print(f"Withdrawn:¥{amt}")
                            self.transactions.append(f"Withdrawn:¥{amt} | Balance: ¥{self.balance}")
                            self.total_withdraw += amt
                        else:
                            print(f"AMT:¥{amt} is not withdrawable")
                            print("-" * 50)
            except ValueError:
                print("Enter a valid value")
            except Exception as e:
                print(f"{e}")


    def show_balance(self):
        print("=" * 50)
        print(f"amt:¥{self.balance} is the current balance")
        print("^" * 50)
        print("input to view the recent transactions","Y/y to see recent transactions","else anything to exit", sep="\n" )
        print("_" * 50)
        ent = str(input("ENTER THE CHOICE: ")).lower()
        try:
            if ent == "y":
                self.show_transaction()
            else:
                print("exiting...")
            print("=" * 50)
        except Exception as e:
            print(f"{e}")


    def show_transaction(self):
        print("~" * 50)
        print("----showing transaction----".center(50))
        try:
            if self.transactions:
        # I don't know what this enumerate is it was suggested when the code didn't work and I checked it with an example and with this code works, so I am using it
                for i, tran in enumerate(self.transactions, start=1):
                    print(f"{i} : {tran}")
            else:
                print("!!no transaction found!!".center(50))

            print("~" * 50)
        except Exception as e:
            print(f"{e}")


    def show_total_deposit(self):
        print("$" * 50)
        print("----showing total deposit----".center(50))
        try:
            print(f"¥{self.total_deposit} is the total deposit done")
            print("$" * 50)
        except Exception as e:
            print(f"{e}")


    def show_total_withdraw(self):
        print("#" * 50)
        print("----showing total withdraw----".center(50))
        try:
            print(f"¥{self.total_withdraw} is the total withdrawn done")
            print("#" * 50)
        except Exception as e:
            print(f"{e}")
    def data(self):
        if self.transactions:
            for i, tran in enumerate(self.transactions, start=1):
                data = f"{i} : {tran}"
                return data
            return None
        else:
            return -1

    def data_saving(self):
        try:
            with open("save.txt","w") as f:
                f.write(str(f"{self.balance}\n"))
                f.write(str(f"{self.total_deposit}\n"))
                f.write(str(f"{self.total_withdraw}\n"))
                for trans in self.transactions:
                    if "\n" in trans:
                        f.write(f"{trans}")
                    else:
                        f.write(f"{trans}\n")
        #I don't know for sure what this error is but i, think it's related to creating a file and not having permission to create it so, I'm using because the exception as e is said to be too broad of a clause without it
        except PermissionError:
            print("Permission Error")
        except Exception as e:
            print(f"{e}")


    def data_load(self):
        try:
            with open("save.txt","r") as f:
                lines = f.readlines()
                if lines:
                    self.balance = int(lines[0])
                    self.total_deposit = int(lines[1])
                    self.total_withdraw = int(lines[2])
                    self.transactions = lines[3:]


                else:
                    self.balance = 0
                    self.transactions = []
        except FileNotFoundError:
            self.balance = 0
            self.transactions = []
            self.data_saving()
        except Exception as e:
            print(f"{e}")




    def main_menu(self):
        inf = [
            "show balance           ¥:  1|S",
            "show transactions      ¥:  2|T",
            "deposit                ¥:  3|D",
            "withdraw               ¥:  4|W",
            "exit the system        ¥:  Q|q",
            "----------sp feature----------",
            "see total deposit      ¥:  6|$",
            "see total withdraw     ¥:  7|#",
        ]
        try:
            active = True
            while active:
                print("*" * 50)
                print("welcome to Banking system".center(50))
                for i in inf:
                    print(i, end="\n")
                print("_" * 50)

                cho = str(input("ENTER THE Option: ")).lower()
                match cho:
                    case "1" | "s":
                        self.show_balance()
                    case "2"|"t":
                        self.show_transaction()
                    case "3"|"d":
                        self.make_deposit()
                    case "4"|"w":
                        self.make_withdraw()
                    case "q":
                        active = False
                        print("exiting system...")
                    case "6" | "$":
                        self.show_total_deposit()
                    case "7" | "#":
                        self.show_total_withdraw()
                    case "data":
                        print(self.data)
                    case _:
                        print("invalid input")
                self.data_saving()
                print("*" * 50)
        #had to play thug of war with match case forgot how to use it
        #had to change deposit and withdraw to make_deposit|withdraw because it was conflicting with self.deposit|withdraw
        except Exception as e:
            print(f"{e}")
            print("shutting down...")

if __name__ == '__main__':
    person1 = Banking()
    person1.data_load()
    person1.main_menu()
