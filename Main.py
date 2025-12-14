from Rotors import endavant, endarrere, avançar_rotor, comprova_notch

alfabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeros = "0123456789"


#Mostrem el menu 
def menu():
    print("         ENIGMA        ")
    print("-----------------------")
    print("   1. Xifrar missatge")
    print("  2. Desxifrar missatge")
    print("   3. Editar rotors")
    print("       4. Sortir")
    print()


def mirar_rotors():
    from Rotors import llegir_rotor
    rotor1 = llegir_rotor("Rotor1.txt")
    rotor2 = llegir_rotor("Rotor2.txt")
    rotor3 = llegir_rotor("Rotor3.txt")
    return [rotor1, rotor2, rotor3]

#Preguntem a l'usuari quina funcionalitat del menu vol fer.
def escollir_opcions():
    while True:
        try: #Utilitzem try/except, ja que el programa amb el que hi ha a try converteix la sortida del usuari a número i si no es un número salta except
            opcio_escollida = int(input("Escull una opcio: "))
            if opcio_escollida == 1:
                xifrar_missatge()
            elif opcio_escollida == 2:
                desxifrar_missatge()
            elif opcio_escollida == 3:
                editar_rotors()
            elif opcio_escollida == 4:
                sortir()
            elif opcio_escollida > 4 or opcio_escollida < 1:
                print("No has introduit cap opcio, torna a probar")
        except ValueError:
            print("No has introduit un número, torna a probar")

#Demanem les posicions inicials dels 3 rotors 
def demanar_posicions_inicials():
    while True:
            l1 = input("Primera lletra (A-Z): ").upper()
            l2 = input("Segona lletra (A-Z): ").upper()
            l3 = input("Tercera lletra (A-Z): ").upper()
            
            #Comprovem si s'ha escrit una lletra
            if (len(l1) == 1 and l1 in alfabet and len(l2) == 1 and l2 in alfabet and len(l3) == 1 and l3 in alfabet):
                return [l1, l2, l3]
            else:
                print("Ha de ser una lletra de A-Z")

def xifrar_missatge():
    print("Has escollit XIFRAR MISSATGE")
    
    #Com no volem accents ni caràcters especials, els substituïm amb un diccionari
    accents = {
        'Á':'A', 'À':'A', 'Ä':'A', 'Â':'A',
        'É':'E', 'È':'E', 'Ë':'E', 'Ê':'E',
        'Í':'I', 'Ì':'I', 'Ï':'I', 'Î':'I',
        'Ó':'O', 'Ò':'O', 'Ö':'O', 'Ô':'O',
        'Ú':'U', 'Ù':'U', 'Ü':'U', 'Û':'U',
        'Ñ':'N'
    }

    missatge_net = ""  #Cadena buida que emmagatzema el misstge sense accents ni caràcters especials
    comptador = 0 #Comptador per agrupació de cinc en cinc
    missatge_agrupat = "" #El mateix per el missatge agrupat de cinc en cinc

    #Preguntem si l'usuari vol cambiar les lletres Nocht
    while True:
        print("Vols editar la lletra Nocht dels rotors? ")
        opcio_editar_rotors = input("SI / NO: ").upper() #Posem el missatge en majuscules per si l'usuari ho escriu diferent
        if opcio_editar_rotors == "SI":
            rotors = mirar_rotors()
            print("\nConfiguració dels rotors")
            posicions = demanar_posicions_inicials() #Crida a la funció per canviar les tres lletres
            rotors[0]["posicio"] = posicions[0]
            rotors[1]["posicio"] = posicions[1]
            rotors[2]["posicio"] = posicions[2]
            break
        else:
            rotors = mirar_rotors()
            break

    #Demanem el missatge
    while True:
        print()
        missatge_original = input("Introdueix el missatge: ")
        if missatge_original == "":
            print("El missatge no pot estar buit o contenir caràcters invàlids")
            continue

        #Convertim el missatge de manera que tregui simbols i agrupi les lletres de cinc en cinc
        else:
            missatge_arreglat = missatge_original.upper().replace(" ", "") #Convertim el missatge a majúsules i treiem espais
            
            #Recorre cada lletra del missatge i la posa dins de la variable missatge_net
            for lletra in missatge_arreglat:
                if lletra in accents:
                    missatge_net += accents[lletra]
                elif lletra in alfabet:
                    missatge_net += lletra

            #Fem el mateix que a dalt, però quan el comptador arriba a 5, afegeix un espai degut a la separació de cinc en cinc
            for lletra in missatge_net:
                missatge_agrupat += lletra
                comptador += 1
                if comptador == 5:
                    missatge_agrupat += " "
                    comptador = 0 #Reiniciem el comptador
            print("Missatge netejat:", missatge_agrupat)
            break  

    resultat_xifrat = "" #Aquí anirà el resultat del xifrat
    comptador_xifrat = 0 #Comptador per agrupació de cinc en cinc

    #Per cada lletra del missatge sense accents ni caràcters especials, es fan els següents passos
    for lletra in missatge_net:
        
        moure_r2 = comprova_notch(rotors[0]) # Si R1 es troba al seu notch, es mou R2
        moure_r3 = comprova_notch(rotors[1]) # El mateix però amb R2 i R3

        #R1 sempre avança
        avançar_rotor(rotors[0])
        
        if moure_r2:
            avançar_rotor(rotors[1])
        
        if moure_r3:
            avançar_rotor(rotors[2])
    
        lletra_temp = endavant(rotors[0], lletra) #Li diem lletra_temp, ja que entra al R1 i surt com una lletra diferent
        lletra_temp = endavant(rotors[1], lletra_temp) #La sortida de R1 va a R2
        lletra_temp = endavant(rotors[2], lletra_temp) #El mateix que l'altra
        
        #La lletra que queda després del xifratge s'afegeix a la variable d'abans 
        resultat_xifrat += lletra_temp
        comptador += 1

        #Si el comptador arriba a 5, o sigui que s'han xifrat cinc lletres, 
        if comptador == 5:
            resultat_xifrat += " "
            comptador = 0 #Reiniciem el contador per cada 5 lletres

    #Obre el fitxer Xifrat.txt en mode escriptura per guardar el missatge 
    with open("Xifrat.txt", "w") as arxiu:
        arxiu.write(resultat_xifrat.strip()) #Escriu el missatge i amb strip eliminem els espais que hi hagin al principi o final de la cadena
        print("\nMissatge xifrat:", resultat_xifrat) #Mostra el resultat xifrat
        print("Guardat a Xifrat.txt") #Ensenya un missatge de que s'ha guardat allà i si mirem a l'esquerra on els fitxers veurem l'arxiu
        
    #Preguntem a l'usuari si vol continuar i tornar al menú
    if decidir_continuar():
        return
    else:
        print("Adeu!")
        exit()


def desxifrar_missatge():
    print("\nHas escollit DESXIFRAR MISSATGE")

    #Carreguem els rotors
    rotors = mirar_rotors()
    print("\nConfiguració dels rotors")

    posicions = demanar_posicions_inicials() #Altre cop demanem les tres lletres
    rotors[0]["posicio"] = posicions[0]
    rotors[1]["posicio"] = posicions[1]
    rotors[2]["posicio"] = posicions[2] 

    #Fem el mateix procediment que havíem fet amb xifrar_missatge
    while True:
        missatge_xifrat = input("\nIntrodueix el missatge xifrat: ")
        missatge_a_desxifrar = ""
        missatge_arreglat = missatge_xifrat.upper()
        
        for lletra in missatge_arreglat:
            if lletra in alfabet:
                missatge_a_desxifrar += lletra

        if missatge_a_desxifrar == "":
            print("El missatge no pot estar buit o contenir caràcters invàlids.")
            continue

        resultat_desxifrat = ""
        comptador = 0

        #El mateix que xifrar_missatge
        for lletra in missatge_a_desxifrar:
            moure_r2 = comprova_notch(rotors[0])
            moure_r3 = comprova_notch(rotors[1])
            
            #R1 sempre avança
            avançar_rotor(rotors[0])
            
            if moure_r2:
                avançar_rotor(rotors[1])
            
            if moure_r3:
                avançar_rotor(rotors[2])

            lletra_temp = endarrere(rotors[2], lletra)
            lletra_temp = endarrere(rotors[1], lletra_temp)
            lletra_temp = endarrere(rotors[0], lletra_temp)
            
            resultat_desxifrat += lletra_temp
            comptador += 1

            if comptador == 5:
                resultat_desxifrat += " "
                comptador = 0

        
        #Obre el fitxer Desxifrat.txt en mode escriptura per guardar el missatge
        with open("Desxifrat.txt", "w") as arxiu:
            arxiu.write(resultat_desxifrat.strip()) #Escriu el missatge i amb strip eliminem els espais al principi o final
            print("\nMissatge desxifrat:", resultat_desxifrat)
            print(f"Missatge: {len(resultat_desxifrat)} lletres, {len(resultat_desxifrat.split())} grups de 5.")
            print("Guardat a Desxifrat.txt")
        
        if decidir_continuar():
            break
        else:
            print("Adeu!")
            exit()

#Demanem editar els rotors
def editar_rotors():
    print()
    print("           EDITAR ROTOR          ")
    print(" Quin rotor vols modificar?")
    print(" 1. Rotor 1")
    print(" 2. Rotor 2")
    print(" 3. Rotor 3")
    print(" 4. Tots els rotors a la vegada")
    print(" 5. Tornar enrere")

    try:
        opcio = int(input("Escull una opció: "))
        
        if opcio == 1:
            canviar_cable_fitxer("Rotor1.txt")
            canviar_notch_fitxer("Rotor1.txt")
            
        elif opcio == 2:
            canviar_cable_fitxer("Rotor2.txt")
            canviar_notch_fitxer("Rotor2.txt")
            
        elif opcio == 3:
            canviar_cable_fitxer("Rotor3.txt")
            canviar_notch_fitxer("Rotor3.txt")
            
        elif opcio == 4:
            print("Has escollit canviar-los tots.")
            canviar_cable_fitxer("Rotor1.txt")
            canviar_cable_fitxer("Rotor2.txt")
            canviar_cable_fitxer("Rotor3.txt")
            canviar_notch_fitxer("Rotor1.txt")
            canviar_notch_fitxer("Rotor2.txt")
            canviar_notch_fitxer("Rotor3.txt")
            
        elif opcio == 5:
            print()
            menu()
            
        else:
            print("Opció incorrecta.")
            
    except ValueError: 
        print("ERROR: Has d'introduir un número.")
    

#En aquesta funció canviem el cablejat del fitxer seleccionat
def canviar_cable_fitxer(nom_fitxer):
    try:
        with open(nom_fitxer, "r") as f:
            linies = f.readlines() #Llegeix tot el que hi ha añ fitxer i ho emmagatzema en linies
            notch_antic = linies[1].strip() #Com el que ens interesa és el cablejat i no el notch, seleccionem la primera linea del fitxer i treiem els espais

        while True: #Es crea un bucle que s'acabarà quan l'usuari introdueixi un cablejat correctem que no estigui dins de les condicions
            nou_cablejat = input(f"Introdueix el nou cablejat per al {nom_fitxer}: ").upper()
            if len(set(nou_cablejat)) != len(nou_cablejat):
                print("ERROR: Hi ha lletres repetides")
            elif len(nou_cablejat) != 26:
                print("ERROR: El nou cablejat ha de contenir 26 lletres exactes")
            elif len(set(nou_cablejat)) != len(nou_cablejat) and len(nou_cablejat) != 26:
                print("ERROR: El teu cablejat no pot tenir lletres repetides i ha de tenir 26 lletres exactes")
            else: #El cablejat es vàlid
                print("Bé!")

                #Com obrim el fitxer en mode escriptura, s'esborra tot el contingut que hi havia en el fitxer i ho tornem a escriure
                with open(nom_fitxer, "w") as e: #S'escriu el cablejat nou i la lletra notch antiga
                    e.write(nou_cablejat + "\n")
                    e.write(notch_antic)
                print(f"Cablejat del {nom_fitxer} actualitzat correctament")
                break

    except FileNotFoundError: #Error per si el fitxer no existeix
        print(f"Error: No he trobat el fitxer {nom_fitxer}.")
        
            
#Aquí fem el mateix que en la funció del cablejat però amb el Notch
def canviar_notch_fitxer(nom_fitxer):
    try:
        with open(nom_fitxer, "r") as f:
            linies = f.readlines()
            cablejat = linies[0].strip()
        
        while True:
            nova_lletra = input(f"Introdueix la nova lletra Notch per al {nom_fitxer}: ").upper()
            if len(nova_lletra) == 1 and nova_lletra in alfabet: #Ens assegurem que l'usuari hagi introduït una lletra
                break
            else:
                print("Error: Ha de ser una sola lletra de la A a la Z.")

        #Tornem a escriure la lletra notch nova i el cablejat antic
        with open(nom_fitxer, "w") as l:
            l.write(cablejat + "\n")
            l.write(nova_lletra)
            
        print(f"{nom_fitxer} actualitzat correctament")
        print(f"Lletra Notch actual del {nova_lletra}:")

    except FileNotFoundError:
        print(f"ERROR: No he trobat el fitxer {nom_fitxer}.")


def sortir():
    print("SEGUR QUE VOLS SORTIR?") #Mostra un missatge de confirmació per l'usuari per si s'ha equivocat al seleccionar l'opció
    print("SI / NO")
    while True:
        try:
            opcio = input("OPCIO: ").upper()
            if opcio == "SI":
                print("ADEU!")
                exit() #S'acaba el programa
            elif opcio == "NO":
                print()
                return #Torna al menú principal
            else:
                print("ERROR: Opcio no valida, has d'introduir SI o NO\n")
        except ValueError:
            print("Introdueix SI o NO")

#EL mateix que la funció sortir
def decidir_continuar():
    print("VOLS CONTINUAR AMB EL PROGRAMA?")
    print("SI / NO")
    while True:
        try:
            opcio = input("OPCIO: ").upper()
            if opcio == "NO":
                print("ADEU!")
                exit()
            elif opcio == "SI":
                print()
                menu() #S'obre el menú ja que vol continuar
                escollir_opcions() #Crida a la funció escollir_opcions per escollir les opcions
            else:
                print("ERROR: Opcio no valida, has d'introduir SI o NO\n")
        except ValueError:
            print("Introdueix SI o NO")


menu()
escollir_opcions()