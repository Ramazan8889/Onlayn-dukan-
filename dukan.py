
kitaplar = {
    "O'tkan kunlar": 7,
    "Shum bola": 4,
    "Kishkene shahzada": 6,
    "Beginner Python": 5
}

balans = 50
sebet = {}

print("===== KITAP DUKANI =====")
print("Balans: $", balans)

while True:
    print("\nKitaplar:")
    for i, (at, baha) in enumerate(kitaplar.items(), 1):
        print(i, at, "-", "$", baha)

    print("\n1. Kitap tanlaw")
    print("2. Sebetti koriw")
    print("3. To'lem")
    print("4. Shigiw")

    tanlaw = input("Tanlan: ")

    if tanlaw == "1":
        at = input("Kitap atın kirgizin: ")

        if at in kitaplar:
            sani = int(input("Neshe dana alasız? "))

            if sani > 0:
                sebet[at] = sebet.get(at, 0) + sani
                print("Kitap sebetke qosıldı!")
            else:
                print("Sanı nadurıs!")

        else:
            print("Bunday kitap joq!")

    elif tanlaw == "2":
        ulıwma = 0
        print("\n===== SEBET =====")

        for at, sani in sebet.items():
            baha = kitaplar[at] * sani
            ulıwma += baha
            print(at, "x", sani, "$", baha)

        print("Ulıwma baha: $", ulıwma)

    elif tanlaw == "3":
        ulıwma = sum(
            kitaplar[at] * sani
            for at, sani in sebet.items()
        )

        if ulıwma == 0:
            print("Sebet bos!")

        elif balans >= ulıwma:
            balans -= ulıwma
            sebet.clear()
            print("To'lem tabıslı ámelge asırıldı!")
            print("Qalǵan balans: $", balans)

        else:
            print("Qarjı jetkilikli emes!")

    elif tanlaw == "4":
        print("Dástúr juwmaqlandı!")
        break

    else:
        print("Nadurıs tanlaw!")
