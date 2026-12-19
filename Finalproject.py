# ==========================================
print("   FINAL PROJECT ")
# ==========================================

def main():
    while True:
        print("\n============================")        
        print("============================")
        print("1. print output")
        print("2. Variables")
        print("3. operators")
        print("4. Loops")
        print("5. Exit")
        print("============================")
        print("==============================")

        choice = input("Choose your Topic ====> ")

        if choice == "1":
            print_Program()
        elif choice == "2":
            variables_Program()
        elif choice == "3":
            operators_Program()
        elif choice == "4":
            loops_Program()
        elif choice == "5":
            print("\nThank you for using Python")
            break
        else:
            print("Please try again.")


# ==========================================
# MENUS
# ==========================================

def print_Menu():
    print("\n======= PRINT STATEMENTS ========")
    print("1. hi ")
    print("2. Welcome")
    print("3. Personal Introduction")
    print("4. Back To Menu")


def variable_Menu():
    print("\n======= VARIABLES ========")
    print("1. String Variable")
    print("2. Integer Variable")
    print("3. Back To Menu")


def operators_Menu():
    print("\n======= OPERATORS ========")
    print("1. Arithmetic Operators")
    print("2. Back To Menu")


def loops_Menu():
    print("\n======= LOOPS ========")
    print("1. For Loop")
    print("2. Back To Menu")


# ==========================================
# PRINT STATEMENTS
# ==========================================

def print_Program():
    while True:
        print_Menu()
        choice = input("\nPlease input your choice ===> ")

        if choice == "1":
            print("\nAndrie Degorio!")
            print("hellow")

        elif choice == "2":
            print("\nWelcome To Final project")
            print(" Code is Fun!")

        elif choice == "3":
            name = "Andoy"
            print(f"\nI am {name} and I am pogi.")

        elif choice == "4":
            break

        else:
            print("\nIWrong Choice!")


# ==========================================
# VARIABLES
# ==========================================

def variables_Program():
    while True:
        variable_Menu()
        choice = input("\n input your choice ===> ")

        if choice == "1":
            name = "Python"
            print("\nProgram:", name)

        elif choice == "2":
            age = 19
            print("\nAge:", age, "Years Old")

       

        elif choice == "3":
            break

        else:
            print("\nINVALID CHOICE!")


# ==========================================
# calculation
# ==========================================

def operators_Program():
    while True:
        operators_Menu()
        choice = input("\nPlease input your choice ===> ")

        if choice == "1":
            a = 6
            b = 7

            print("\nADDITION:", a + b)
            print("SUBTRACTION:", a - b)
            print("MULTIPLICATION:", a * b)
            print("DIVISION:", a / b)
            print("MODULUS:", a % b)
    
               
           

        elif choice == "2":
            break

        else:
            print("\nINVALID CHOICE!")


# ==========================================
# LOOPS
# ==========================================

def loops_Program():
    while True:
        loops_Menu()
        choice = input("\nPlease input your choice ===> ")

        if choice == "1":
            print("\nFOR LOOP")
            for number in range(0, 11, 1):
                print(number)

 

        elif choice == "2":
            break

        else:
            print("\nINVALID CHOICE!")


# ==========================================
# RUN PROGRAM
# ==========================================

main()