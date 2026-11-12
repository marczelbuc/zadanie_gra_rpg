ekwipunek = {"miecz": 1, "mikstura": 3, "zloto": 50}
def pokazywanie():
    for item in ekwipunek:
        print(f"{item} o ilosci: {ekwipunek[item]}")
      
def dodaj():
  dodany = input("co chciałbyś dodać:")
  ilosc = int(input("ile tego chcesz dodać:"))
  if ilosc <=0:
    print("podaj liczbę dodatnią")
  elif dodany in ekwipunek:
    ekwipunek[dodany] += ilosc
    print ("dodano przedmiot do ekwipunku")
  else:
    ekwipunek[dodany] = ilosc
    print ("dodano nowy przedmot do ekwipunku")
    
def uzyj():
  uzywanie = input("co chcesz uzyc:")
  if uzywanie == "zloto":
    print("nie mozesz tego uzyc")
  elif uzywanie in ekwipunek:
    ekwipunek[uzywanie] -= 1
    print("uzyto oraz zmniejszono ilosc przedmiotu o jeden")
    if ekwipunek[uzywanie] == 0:
      del ekwipunek[uzywanie]
      print("uzyto oraz usunieto przedmiot z ekwipunku")
  else:
    print("nie masz takiego przedmiotu")
 
    
def sprawdz():
  sprawdzanie = input("co chcesz sprawdzic:")
  if sprawdzanie in ekwipunek:
    print(f"{sprawdzanie} o ilosci: {ekwipunek[sprawdzanie]}")
  else:
    print("nie masz takiego przedmiotu")

def menu():
    while True:
        print("1. Pokaz przedmioty")
        print("2. Dodaj przedmiot")
        print("3. Uzyj przedmiotu")
        print("4. Sprawdz przedmiot")
        print("5. Wyjdz")

        wybor = int(input("Wybierz co robisz: "))

        if wybor == 1:
            pokazywanie()
        elif wybor == 2:
            dodaj()
        elif wybor == 3:
            uzyj()
        elif wybor == 4:
            sprawdz()
        elif wybor == 5:
            print("Koniec")
            break
        else:
            print("wybierz ponownie opcję od 1 do 5 :)")

menu()
