print("*** Arvu numbrid ***")#kirjutasin (")
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #kirjutasin ")"6
        break
    except ValueError: #kirjutasin ":"
        print("See ei ole täisarv")
if arv == 0: #kirjutasin üks =
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0 #kutsutatud "="
    b = arv
    while b > 0:
        number = b % 10
        summa += number #kirjutasin "+="
        kogus += 1
        b = b // 10  #kirjutasin "TAB"
    print("Arvus on", kogus, "numbrit") #pärast kogus kirjutasin ","
    print("Numbrite summa:", summa)