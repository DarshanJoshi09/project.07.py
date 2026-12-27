import datetime
import time
import math
import random
import uuid
import file_helper

while True:
    print("==============================")
    print("Welcome to Multi-Utility Toolkit")
    print("==============================")
    print("Choose an option:")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")
    print("==============================")

    ch = input("Enter your choice: ")

    # 1. Datetime and Time Operations
    if ch == "1":
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        while True:
            sub = input("Enter your choice: ")

            if sub == "1":
                now = datetime.datetime.now()
                print("\nCurrent Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))
                print("==============================")

            elif sub == "2":
                d1 = input("\nEnter the first date (YYYY-MM-DD): ")
                d2 = input("Enter the second date (YYYY-MM-DD): ")
                date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
                date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")
                diff = date2 - date1
                print("Difference:", diff.days, "days")
                print("==============================")

            elif sub == "3":
                now = datetime.datetime.now()
                print("\nFormatted Date:", now.strftime("%d-%m-%Y"))
                print("==============================")

            elif sub == "4":
                input("\nPress Enter to start...")
                start = time.time()
                input("Press Enter to stop...")
                end = time.time()
                print("Elapsed Time:", end - start, "seconds")
                print("==============================")

            elif sub == "5":
                sec = int(input("\nEnter seconds: "))
                while sec > 0:
                    print(sec)
                    time.sleep(1)
                    sec = sec - 1
                print("Time over!")
                print("==============================")

            elif sub == "6":
                break

            else:
                print("Invalid choice!")

    # 2. Mathematical Operations
    elif ch == "2":
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        while True:
            sub = input("Enter your choice: ")

            if sub == "1":
                n = int(input("\nEnter a number: "))
                fact = 1
                for i in range(1, n + 1):
                    fact = fact * i
                print("Factorial:", fact)
                print("==============================")

            elif sub == "2":
                p = float(input("\nEnter principal amount: "))
                r = float(input("Enter rate of interest (in %): "))
                t = float(input("Enter time (in years): "))
                ci = p * (1 + r / 100) ** t
                print("Compound Interest:", ci)
                print("==============================")

            elif sub == "3":
                deg = float(input("\nEnter angle in degrees: "))
                rad = math.radians(deg)
                print("sin:", math.sin(rad))
                print("cos:", math.cos(rad))
                print("tan:", math.tan(rad))
                print("==============================")

            elif sub == "4":
                radius = float(input("\nEnter radius of circle: "))
                area = 3.14 * radius * radius
                print("Area of Circle:", area)
                print("==============================")

            elif sub == "5":
                break

            else:
                print("Invalid choice!")

    # 3. Random Data Generation
    elif ch == "3":
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")

        while True:
            sub = input("Enter your choice: ")

            if sub == "1":
                a = int(input("\nEnter start number: "))
                b = int(input("Enter end number: "))
                print("Random Number:", random.randint(a, b))
                print("==============================")

            elif sub == "2":
                n = int(input("\nEnter list size: "))
                mylist = []
                for i in range(n):
                    mylist.append(random.randint(1, 50))
                print("Random List:", mylist)
                print("==============================")

            elif sub == "3":
                length = int(input("\nEnter password length: "))
                chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890@#!"
                pwd = ""
                for i in range(length):
                    pwd = pwd + random.choice(chars)
                print("Generated Password:", pwd)
                print("==============================")

            elif sub == "4":
                otp = random.randint(1000, 9999)
                print("\nGenerated OTP:", otp)
                print("==============================")

            elif sub == "5":
                break

            else:
                print("Invalid choice!")

    # 4. Generate Unique Identifiers (UUID)
    elif ch == "4":
        print("\nGenerate Unique Identifiers (UUID):")
        print("Generated UUID:", uuid.uuid4())
        print("==============================")

    # 5. File Operations (Custom Module)
    elif ch == "5":
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")

        while True:
            sub = input("Enter your choice: ")

            if sub == "1":
                name = input("\nEnter file name: ")
                file_helper.create_file(name)
                print("==============================")

            elif sub == "2":
                name = input("\nEnter file name: ")
                text = input("Enter data to write: ")
                file_helper.write_file(name, text)
                print("==============================")

            elif sub == "3":
                name = input("\nEnter file name: ")
                file_helper.read_file(name)
                print("==============================")

            elif sub == "4":
                name = input("\nEnter file name: ")
                text = input("Enter data to append: ")
                file_helper.append_file(name, text)
                print("==============================")

            elif sub == "5":
                break

            else:
                print("Invalid choice!")

    elif ch == "6":
        print("\nExplore Module Attributes:")
        mod = input("Enter module name to explore: ")
        print("Available Attributes in", mod, "module:")

        if mod == "math":
            print(dir(math))
        elif mod == "random":
            print(dir(random))
        elif mod == "datetime":
            print(dir(datetime))
        elif mod == "uuid":
            print(dir(uuid))
        elif mod == "time":
            print(dir(time))
        else:
            print("Module not found!")
        print("==============================")

    # 7. Exit
    elif ch == "7":
        print("\n==============================")
        print("Thank you for using the Multi-Utility Toolkit!")
        print("==============================")
        break

    else:
        print("Invalid choice!")
