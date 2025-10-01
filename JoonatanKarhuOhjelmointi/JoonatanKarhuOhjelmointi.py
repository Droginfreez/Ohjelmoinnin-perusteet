#Ohjelmointiprojekti - Joonatan Karhu



#Osion 1 funktio
def Osio1():
  print("-- Osio 1 --")
  numero1 = int(input("Anna luku 1: "))
  numero2 = int(input("Anna luku 2: "))
  tulos = numero1 + numero2
  print("Tulos on " +str(tulos))
  print("")
  Osio3()

#Osion 2 funktio
def Osio2():
  print("-- Osio 2 --")
  kuukaudet = int(input("Anna tukikuukaudet: "))
  
  if (kuukaudet > 12):
    print("Syötä opintotukikuukaudet vuodessa väliltä 1-12")
    Osio2()
  tuenMaara = float(input("Anna opintotuen määrä: "))
  kokonaisTuki = kuukaudet * tuenMaara
  print("Opintotuen määrä on " +str(kokonaisTuki) + "€ vuodessa")
  print("")
  Osio3()

#Osion 3 funktio
def Osio3():
  print("0 - Lopeta ohjelma")
  print("1 - Plus-laskin ")
  print("2 - Opintotuki")
  print("3 - Ohjeet")
  print("4 - Nelilaskin")
  print("5 - Alkuluku")
  valitseOsio = input("Valitse toiminto 0-5: ")
  
  if (valitseOsio == "1"):
    Osio1()
    
  elif (valitseOsio == "2"):
    Osio2()
    
  elif (valitseOsio == "3"):
    Osio3()
    
  elif (valitseOsio == "4"):
    Osio4()
  
  elif (valitseOsio == "5"):
    Osio5()
    
  elif (valitseOsio == "0"):
    print("Suljetaan ohjelma")
    return()

  else:
    print("Syötä vaadittu arvo")
    print()
    Osio3()

#Osion 4 funktio
def Osio4():
  print("-- Osio 4 --")
  luku1 = int(input("Anna luku 1: "))
  luku2 = int(input("Syötä luku 2: "))
  plus = luku1 + luku2
  miinus1 = luku1 - luku2
  miinus2 = luku2 - luku1
  kerto = luku1 * luku2
  jako1 = luku1 / luku2
  jako2 = luku2 / luku1
  jakojaannos1 = luku1 % luku2
  jakojaannos2 = luku2 % luku1
  print (f"{luku1} + {luku2} = {plus}" )
  print (f"{luku1} - {luku2} = {miinus1}" )
  print (f"{luku2} - {luku1} = {miinus2}" )
  print (f"{luku1} * {luku2} = {kerto}" )
  print (f"{luku1} / {luku2} = {jako1}" )
  print (f"{luku2} / {luku1} = {jako2}" )
  print (f"{luku1} % {luku2} = {jakojaannos1}" )
  print (f"{luku2} % {luku1} = {jakojaannos2}" )
  print("")
  Osio3()

#Osion 5 funktio
def Osio5():
  print("-- Osio 5 --")
  print("**Alkuluku**")
  onAlkuLuku = False
  alku = int(input("Syötä luku tarkistaaksesi onko se alkuluku: "))
  if (alku <= 1):
    print("Luku " + str(alku)+ " ei ole alkuluku")
  elif (alku > 1):
    for i in range (2, alku):
      if (alku % i) == 0:
        break
    else:
      onAlkuLuku = True
    if (onAlkuLuku == True):
      print("Luku " + str(alku) + " on alkuluku")
    else:
      print("Luku " + str(alku) + " ei ole alkuluku")
  print("")
  Osio3()
  
Osio3()

#Kirjoita loppuosioiden funktiot samalla kaavalla...

#Ylle kirjoitettujen funktioiden kutsut ja kommentti siitä mitä opit kyseisessä osiossa:

#Tässä viikkotehtävässä ei tullut mitään uutta, sillä olin aikaisemmassa koulutuksessa ohjelmoinut javalla 
#ja sitä pystyi helposti soveltamaan tähän
#Osio1()

#Viikkotehtävä 2 piti vähän virkistellä muistia tyypeistä ja muuttujista, mutta aika hyvin oli mielessä
#miten niitä hyödynnetään. Aluksi yritin tehdä "tuenMaara" kohtaa ilman liukuluku- tyyppiä ja tulokseksi tuli sekalaisia numeroita.
#Osio2()

#Viikkotehtävä 3 olin tehnyt samantapaisia valikoita ohjelmiini aikaisemmin, joten sen tekeminen ei tuottanut vaikeuksia
#Osio3()

#Viikkotehtävä 4 Meni nopeasti ja vaivattomasti, "print" lauseketta kirjoittaessa oli jäänyt + merkki puuttumaan
#ja hain netistä apua kun en huomannut ongelmaa
#ja samalla selvisi että print(f"") käyttäminen on ilmeisesti käytännöllisempi tapa numeroiden ja tekstin printtaukseen.
#Osio4()

#Osio 5 viikkotehtävä oli aika helppo ja nopea tehdä, katsoin netistä vähän apua for- loopin tekemiseen
#Osio5()