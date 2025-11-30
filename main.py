while True :
    # Global Variables
    userId = 0
    userSugar = 0

    # Functions
    def menuDisplay(Menu):
        en = 30
        print("#" * en)
        for i in Menu:
            print(f"<{i["id"]}>   {i["coffee"]}   {i["price"]} Dh")
        print("#" * en)
    def choseCoffe(Menu):
        global userId
        userId = int(input("Enter coffee id : "))

        while userId > len(Menu) or userId <= 0:
            print("id out of range")
            userId = int(input("Enter coffee id : "))
    def sugar():
        global userSugar
        userSugar = int(input("Enter sugar : "))
        while userSugar < 0 or userSugar > 2:
            print("the available doses <0><1><2> : ")
            userSugar = int(input("Enter sugar : "))
    def payment(Menu,userSugar):
        price = int(input(f"you should pay {Menu[userId - 1]["price"]} Dh : "))
        while price < Menu[userId - 1]["price"]:
            price = int(input(f"You should pay {Menu[userId - 1]['price']} Dh: "))

        if price > Menu[userId - 1]["price"]:
            print(
                f"Change: {price - Menu[userId - 1]['price']} Dh\nYour coffee '{Menu[userId - 1]['coffee']}' with {userSugar} sugar is ready."
            )
        else:
            print(
                f"Your coffee '{Menu[userId - 1]['coffee']}' with {userSugar} sugar is ready."
            )

    # Menu Data
    Menu = [
        {"id": 1, "coffee": "Espresso", "price": 5},
        {"id": 2, "coffee": "Americano", "price": 5},
        {"id": 3, "coffee": "Coffee with milk", "price": 6},
        {"id": 4, "coffee": "Cappuccino", "price": 7},
        {"id": 5, "coffee": "Hot chocolate", "price": 4},
        {"id": 6, "coffee": "Chocolate milk", "price": 5},
        {"id": 7, "coffee": "Mocha", "price": 8},
        {"id": 8, "coffee": "Coffee cream", "price": 6}
    ]

    # Functions Calls
    menuDisplay(Menu)
    choseCoffe(Menu)
    sugar()
    payment(Menu,userSugar)
    print("\n\n")
