rooms = [[101, "Single", 1000, "Available", "", 0],
         [102, "Double", 1500, "Available", "", 0],
         [103, "Deluxe", 2000, "Available", "", 0]]

payments = []

while True:
    print("\n1.Show  2.Book  3.Check-In  4.Check-Out  5.Payment  6.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        for r in rooms:
            print(r)

    elif ch == 2:
        rno = int(input("Enter room number: "))
        name = input("Enter name: ")
        for r in rooms:
            if r[0] == rno and r[3] == "Available":
                r[3] = "Booked"
                r[4] = name
                print("Room booked")

    elif ch == 3:
        rno = int(input("Enter room number: "))
        for r in rooms:
            if r[0] == rno and r[3] == "Booked":
                r[3] = "Checked-In"
                print("Checked-In")

    elif ch == 4:
        rno = int(input("Enter room number: "))
        days = int(input("Enter days: "))
        for r in rooms:
            if r[0] == rno:
                bill = r[2] * days
                print("Total bill:", bill)
                r[3] = "Available"
                r[4] = ""
                r[5] = 0

    elif ch == 5:
        amt = int(input("Enter amount: "))
        payments.append(amt)
        print("Payment recorded")

    elif ch == 6:
        break
