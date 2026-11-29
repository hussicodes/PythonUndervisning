import json

while True:
    try:
        with open('tlfbog.json','r') as f:
            venner = json.load(f)
    except FileNotFoundError:
        venner = {}

    hvad_vil_du = input ("1. tilføj ven\n2. vis alle\n3. sluk\n")
    if hvad_vil_du.lower() == "tilføj ven" or hvad_vil_du.lower() == "1":
        ven_navn = input("Skriv vens navn\n")
        ven_nummer = input("Skriv vens telefon nummer\n")
        venner[ven_navn] = ven_nummer
        print(f"{ven_navn} er tilføjet til telefonbog\n")
        
    elif hvad_vil_du.lower() == "vis alle" or hvad_vil_du.lower() == "alle" or hvad_vil_du.lower() == "vis" or hvad_vil_du.lower() == "2":
        for navn, phone in venner.items():
            print(navn, phone)

    elif hvad_vil_du.lower() == "sluk" or hvad_vil_du.lower() == "3":
        break

    with open ('tlfbog.json', 'w') as f:
        json.dump(venner, f, indent=4)