#Ohjelmointiprojekti - Joonatan Karhu
import random
import psutil



#Osion 1 funktio
def Osio1():
  print("-- Osio 1 --")
  numero1 = int(input("Anna luku 1: "))
  numero2 = int(input("Anna luku 2: "))
  tulos = numero1 + numero2
  print("Tulos on " +str(tulos))
  print("")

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

#Osion 3 funktio
def Osio3():
  while True:
    print("0 - Lopeta ohjelma")
    print("1 - Plus-laskin ")
    print("2 - Opintotuki")
    print("3 - Ohjeet")
    print("4 - Nelilaskin")
    print("5 - Alkuluku")
    print("6 - NigerianIp")
    print("7 - Satunnaiset luvut")
    print("8 - Asennustiedosto")
    print("9 - IpAddress")
    print("10 - PsUtil")
  

    try:
      valitseOsio = int(input("Valitse toiminto 0-10: "))
    except ValueError:
      print("Väärä syöte, syötä kokonaisluku väliltä 0-10")
      print("")
      continue

    if not (0 <= valitseOsio <= 10):
      print("Väärä syöte, syötä kokonaisluku väliltä 0-10")
      print("")
      continue

    if valitseOsio == 0:
      print("Suljetaan ohjelma")
      break

    elif valitseOsio == 1:
      Osio1()
    elif valitseOsio == 2:
      Osio2()
    elif valitseOsio == 3:
      print("-- Ohjeet --")
    elif valitseOsio == 4:
      Osio4()
    elif valitseOsio == 5:
      Osio5()
    elif valitseOsio == 6:
      Osio6()
    elif valitseOsio == 7:
      Osio7()
    elif valitseOsio == 8:
      Osio8()
    elif valitseOsio == 9:
      Osio9()
    elif valitseOsio == 10:
      Osio10()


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
  
def Osio6():
  print("--Osio 6--")
  ipAddresses = {
    "1.172.152.0 / 21": "Finland",
    "31.204.64.96 / 27": "Finland",
    "31.204.65.64 / 27": "Finland",
    "41.57.120.0 / 22": "Nigeria",
    "31.204.66.96 / 27": "Finland",
    "41.58.0.0 / 16": "Nigeria",
    "31.217.192.0 / 21": "Finland",
    "32.42.136.9 / 29": "Finland",
    "32.106.148.0 / 24": "Finland",
    "41.67.128.0 / 18": "Nigeria",
    "32.106.181.0 / 24": "Finland",
    "32.106.182.0 / 24": "Finland"
  }
  nigerianIPs = []
  for ip, country in ipAddresses.items():
    if country == "Nigeria":
        nigerianIPs.append(ip)
  print("Nigerialaiset IP-osoitteet:")
  for ip in nigerianIPs:
    print(ip)
  print("")

random_numerot = []
def Osio7():
  print("--Osio 7--")
  random_numerot.clear()
  x=0
  while (x < 40):
    luku = random.randint(-10,10)
    random_numerot.append(luku)
    x+=1
  Odds()
  Evens()
  Positives()
  Negatives()
  HowManyZeros()
  
def Odds():
  print("\nParittomat luvut:")
  for i in random_numerot:
    if i % 2 != 0:
      print(i, end=" ")
  print()
  
def Evens():
  print("\nParilliset luvut:")
  for i in random_numerot:
    if i % 2 == 0:
      print(i, end=" ")
  print()
  
def Positives():
  print("\nPositiiviset luvut:")
  for i in random_numerot:
    if i > 0:
      print(i, end=" ")
  print()
      
def Negatives():
  print("\nNegatiiviset luvut:")
  for i in random_numerot:
    if i < 0:
      print(i, end=" ")
  print()

def HowManyZeros():
  print("\nNollat:")
  for i in random_numerot:
    if i == 0:
      print(i, end= " ")
  print()
  
def Osio8():
  print("--Osio 8--")
  input_name = input("Syötä nimi: ")
  input_organization = input("Syötä organisaation nimi: ")
  input_server = input("Syötä serverin ip-osoite: ")
  input_port = input("Syötä portti: ")
  input_file = input("Syötä tiedostonimi: ")
  output_filename = input("Anna uuden .ini-tiedoston nimi: ")
  
  multi_line_string = ("; last modified 1 April 2001 by John Doe\n"
  "[owner]\n"
  "name=" + input_name + "\n"
  "organization=" + input_organization + "\n"
  "\n"
  "[database]\n"
  "; use IP address in case network name resolution is not working\n"
  "server=" + input_server + "\n"
  "port=" + input_port + "\n"
  "file='" + input_file + "'\n")
  
  with open(output_filename, "w", encoding="utf-8") as f:
    f.write(multi_line_string)

  print(f"INI-tiedosto '{output_filename}' luotu onnistuneesti!")
  
def Osio9():
    print("-- Osio 9 --")
    class IPAddress:
        def __init__(self, ip, hostname, asn, isp):
            self.ip = ip
            self.hostname = hostname
            self.asn = asn
            self.isp = isp

        def Printdetails(self):
            print(self.ip, self.hostname, self.asn, self.isp)
    IPAddresses = []
    while True:

      ip = input("Syötä IP-osoite: ")
      hostname = input("Syötä hostname: ")
      asn = int(input("Syötä ASN: "))
      isp = input("Syötä ISP: ")

      ip_object = IPAddress(ip, hostname, asn, isp)
      IPAddresses.append(ip_object)

      for ip_obj in IPAddresses:
        ip_obj.Printdetails()

      uusi_ip = str(input("Haluatko syöttää uuden IP-Osoitteen? Syötä 'K' tai 'Kyllä', syötä jotain muuta jos haluat lopettaa ohjelman suorituksen: "))
      if uusi_ip != "K" and uusi_ip != "Kyllä":
        break
      
def Osio10():
    print("--Osio 10--")
    print(psutil.net_io_counters(pernic=True))
    #Verkkoliikennetilastot
    
    print(psutil.net_if_addrs()['WLAN'][1])
    #Verkkokortin IP ja MAC-osoitetiedot
    
    
    print(psutil.net_if_stats()['WLAN'])
    #kertoo verkkokortin ominaisuudet ja tilan
    
    print(psutil.net_connections())
    #palauttaa listan kaikista järjestelmän verkko-yhteyksistä
    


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

#Osio 6 viikkotehtävässä ei ollut pahemmin haasteita piti katsoa appendin käyttöön vähän apua
#Osio6()

#Osio 7 Viikkotehtävässä selvitin ensiksi miten saan satunnaisia lukuja generoitua ja tein sen importtaamalla "random" kirjaston
#itse listan muodostaminen loopilla sekä lukujen seulominen oli yksinkertaista

#Osio 8 Viikkotehtävä oli aika helppo tehdä esimerkkikoodin avulla, lisäsin vain käyttäjän syötteen kysyvät kentät
#Sekä tiedoston luomisen kuten tuntitehtävässä

#Osio 9 Viikkotehtävää varten piti katsoa vähän luokkien toimintaa, mutta itse koodin kirjoittaminen oli yksinkertaista

#Osio 10 katsoin netistä sekä psutilin dokumentaatiosta sen toimintaa, jolloin Psutilin käyttö oli helppoa

#Ohjelmointiprojektin viimeistely meni sujuvasti, tein validoinnin vain osiovalikkoon, sekä siistin koodia hieman