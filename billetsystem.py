import sys
billetdict = {}
billetpriser = {
    "standard": 100,
    "ung": 50,
    "studerende": 75,
    "vip": 200
}

################################################################################################################################
def bruger_opret():
    brugere = input ("\nIndtast bruger:\n")
    if brugere.lower() == "admin":
        admin_svar = input ("\nVil du slukke systemet eller se alle reservationer? sluk/alle\n")
        if admin_svar == "alle":
            return alle_reservationer()
        elif admin_svar == "sluk":
            sluk_svar = input("\nVil du slukke systemet?\n")
        if sluk_svar == "ja":
            sys.exit()
        elif sluk_svar != "ja":
            return bruger_opret()
        
    elif brugere not in billetdict:
         opret_bruger = input ("\nBruger ikke fundet.\nVil du oprette en ny bruger? (ja/nej):\n")
         if opret_bruger.lower() == "ja":
            brugernavn = input ("\nOpret Brugernavn:\n")
            if brugernavn in billetdict:
                print("\nBruger eksistere allerede i systemet.\n")
                return bruger_opret()
            else:
                bruger_alder = int(input("\nHvor gammel er du?\n"))
                billetdict[brugernavn] = {
                    "alder": bruger_alder
                }
                return billet_bestil(brugernavn)
            
         elif opret_bruger.lower() == "nej":
             print("\nBruger ikke oprettet.\n")
             return bruger_opret()
         
         elif opret_bruger.lower() != "ja" or opret_bruger.lower() != "nej":
             print("\ninput ikke validt, retunere til start.\n")
             return bruger_opret()
    else:
        print("\nBruger fundet\n")
        return reservationer(brugere)
################################################################################################################################
def billet_bestil(brugernavn):

    event = input("\nHvilket event vil du gerne bestille billet til?\nFilm 1 eller film 2?\n")

    if event.lower() == "film 1" or event.lower() == "film 2":
        if event not in billetdict[brugernavn]:
            billetdict[brugernavn][event] = {}
    elif event.lower() != "film 1" or event != "film 2":
        print("\nDette event findes ikke\n")
        return billet_bestil(brugernavn)
    totalpris = 0

    while True:

        billet_type = input(
            "\nHvilken type billet vil du bestille?\n"
            "Standard = 100 kr.\n"
            "Ung = 50 kr.\n"
            "Studerende = 75 kr.\n"
            "VIP = 200 kr.\n"
        ).lower()

        if billet_type not in billetpriser:
            print("\nUgyldig billettype.\n")
            continue
        if billet_type == "vip":
            print("\n*** TILLYKKE! Du har valgt en VIP-billet! ***")
            print("Du får adgang til vores særlige VIP-område.\n")
        
        antal_billet = int(input("\nHvor mange billetter vil du bestille?\n"))

        billetdict[brugernavn][event][billet_type] = antal_billet

        pris = billetpriser[billet_type] * antal_billet
        if billet_type != "ung":
            totalpris += pris

        print(f"\nPris for denne bestilling: {pris} kr.\n")

        svar = input("\nVil du bestille flere billetter? (ja/nej):\n")

        if svar.lower() == "nej":
            if all(billet == "ung" for billet in billetdict[brugernavn][event]):
                print("\nDu kan ikke bestille ung-biletter alene.\n")
                del billetdict[brugernavn][event]
                return bruger_opret()
            
            print(f"\nSamlet pris for {event}: {totalpris} kr.\nBetaling foregår ved fremmøde. Ved bestlilling af studerende billet, bedes studie ID vises ved betaling.\n")
            return bruger_opret()
    
        
################################################################################################################################
def reservationer(brugernavn):
    print("\nReservationsoversigt\n")
    for event in billetdict[brugernavn]:
        if event == "alder":
            continue
        
        print(event)

        for billet_type, antal in billetdict[brugernavn][event].items():
            print(billet_type, antal)

            svar = input("\nVil du slette dine reservationer eller bestille nye billetter? (bestil/slet/nej):\n")
            if svar.lower() == "bestil":
                return billet_bestil(brugernavn)
            
            elif svar.lower() == "slet":
                svar = input("\nHvilket event vil du gerne slette? Film 1/film 2:\n")

                if svar in billetdict[brugernavn]:
                    del billetdict[brugernavn][svar]
                    print("\nReservation slettet\n")
                    return bruger_opret()
                
                else:
                    print("\nFejl. Du har ikke nogen reservation under dette event\n")
                    return reservationer(brugernavn)
                
            elif svar.lower() == "nej":
                print("\nretunere til start\n")
                return bruger_opret()
            
            elif svar.lower() != "nej" or svar.lower() != "bestil" or svar.lower() != "slet":
                print("\ninput ikke validt, retunere til reservationer.\n")
                return reservationer(brugernavn)
################################################################################################################################
def alle_reservationer():
    print("\nALLE RESERVATIONER\n")

    for brugernavn, brugerdata in billetdict.items():
        print(f"Brugernavn: {brugernavn}")
        print(f"Alder: {brugerdata['alder']}")

        for event, billetter in brugerdata.items():

            if event == "alder":
                continue

            print(f"\nReservation: {event}")

            for billet_type, antal in billetter.items():
                print(f"{antal} {billet_type}")

        print("--------------------")
    return bruger_opret()
################################################################################################################################
def main():
    global billetdict  
    state = bruger_opret # stadie
    while state:
        state = state() # State Machine kører
    print("done with states")
################################################################################################################################
main()