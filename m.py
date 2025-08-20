name_book = []
description = []
Category = []
Name_of_the_author = []
date = []
while True:
    print("-1- Add book")
    print("-2- Go to the book at home")
    print("-3-Book purchase")
    print("-4-Go to the purchase process")
    print("-5-The second stage of buying books")
    print("-6-The final stage of buying a book")
    print("--/7/--exit")
    mod = int(input("Choose an option: "))
    if mod==1:
        name = input("name book: ")
        name_you = input("Name of the author: ")
        tozih = input("description: ")
        dasteh = input("Category: ")
        tarihk = input("date: ")
        name_book.append(name)
        description.append(tozih)
        Category.append(dasteh)
        Name_of_the_author.append(name_you)
        date.append(tarihk)
        print(f"book{name}You are registered.")
    if mod==2:
        list[1] in name_book
        list[2] in name_book
        list[3] in name_book
        list[4] in name_book
        list[5] in name_book
        print(name_book)
    if mod==3:
        print("If you are a customer, select option 4.")
    elif mod==4:
        print("Complete your details.")
        cod_meli = []
        name_m = []
        l = input("name you: ")
        k = input("cod meli: ")
        name_m.append(l)
        cod_meli.append(k)
    elif mod==5:
        print("Select the desired book number to purchase.")
        print(name_book)
    elif mod==6:
        g = int(input("Type the number: "))
        name_book.pop(g)
        print("--Your book has been purchased--")
    elif mod==7:
        print("You're out of the program, goodbye")
        break
    else:
        print("Invalid choice. Please try again.")