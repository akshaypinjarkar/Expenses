expenseslist = []

print("Aapka swagat he")
print("Kripaya khalil paiki ek paryay niwada")
print("Jr tumhala kharch add karaycha aahe tr 1 number nivda")
print("jr total kharch pahaycha ye tr 2 number nivda")
print("jr tumhala total kharch kiti zala pahaycha ye tr 3 nivda")
print("exit sath 4 nivda")



while True:
    choice = int(input("krupaya aapla paryay type kara :"))
    if choice == 1:
        date = input("kontya diwshi kharch kela type kara")
        category = input("kotya prakarcha kharch kela tyep kara (e.g. dress, book, makeup, food) :")
        description = input("kharch kasha sathi kel tyachi mahiti dya :")
        amount = int(input("paise kiti kharch kela te liha"))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }
        expenseslist.append(expense)
        print("details update kar di gyi he")

    elif choice == 2:
        if len(expenseslist) == 0:
            print("please expense something first")
        else:
            count = 1
            for eachkharch in expenseslist:
                print(f"kharcha number {count} : {eachkharch['date']} {eachkharch['category']} {eachkharch['description']} {eachkharch['amount']}" )
                count = count + 1
    elif choice == 3:
        total = 0
        for eachkharcha in expenseslist:
            total = total + eachkharcha["amount"]
        print("aapka total kharch hua he :", total)

    elif choice == 4:
        break

    else:
        print("proper input de 1, 2, 3, 4")


