alfabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def llegir_rotor(nom_fitxer):
    with open(nom_fitxer, "r") as f: #Obrim el fitxer .txt del rotor que toca
        linies = f.read().split() #Les llegim per guardar la primera línia com a cablejat i la segona com a lletra Nocht
    if linies == "": #Si no hi ha res en Rotor x.txt es guarda el següent
        return {"cablejat": alfabet, "notch": "Z", "posicio": "A"}

    cablejat = linies[0].strip()
    if len(linies) > 1:
        notch = linies[1].strip()
    else:
        notch = "Z"
    return {"cablejat": cablejat, "notch": notch, "posicio": "A"}

def avançar_rotor(rotor):

    #Traduïm la lletra del rotor a un número
    posicio = (alfabet.index(rotor["posicio"]) + 1) % 26 #Si la posició és l'última, 26%26 el residu és 0, per tant, torna a començar
    rotor["posicio"] = alfabet[posicio] #Guardem el número nou a lletra
    
#Comprova que la posició actual del rotor coincideix amb la seva lletra Notch
def comprova_notch(rotor):
    return rotor["posicio"] == rotor["notch"]

#AQUESTA FUNCIÓ NO ÉS 100% IA PERÒ SÍ QUE ENS HEM AJUDAT D'ELLA PER A FER-LA
def endavant(rotor, lletra):
    index_lletra = alfabet.index(lletra)#Convertim la lletra en número
    index_posicio = alfabet.index(rotor["posicio"])#Convertim la lletra actual del rotor en número
    posicio_entrada_rotor = (index_lletra + index_posicio) % 26 #Sumem l'entrada amb la posició del rotor

    lletra_sortida_cablejat = rotor["cablejat"][posicio_entrada_rotor] #Mira al cablejat desordenat quina lletra hi ha a la posició calculada
    index_sortida_cablejat = alfabet.index(lletra_sortida_cablejat) #Converteix la lletra que ha sortit del cablejat en el número que li pertany d'abecedari

    index_sortida_final = (index_sortida_cablejat - index_posicio) % 26 #Restem les posicions i guardem la lletra de la posició  donada de l'alfabet 
    return alfabet[index_sortida_final]


#AQUESTA FUNCIÓ NO ÉS 100% IA PERÒ SÍ QUE ENS HEM AJUDAT D'ELLA PER A FER-LA
def endarrere(rotor, lletra):

    #Al igual que abans calculem per on entra la lletra
    index_lletra = alfabet.index(lletra)
    index_posicio = alfabet.index(rotor["posicio"])
    posicio_entrada_rotor = (index_lletra + index_posicio) % 26

    
    index_lletra_cablejat = rotor["cablejat"].index(alfabet[posicio_entrada_rotor]) #Busquem a quina posició es troba la lletra dins del cablejat desordenat
    index_final = (index_lletra_cablejat - index_posicio) % 26

    return alfabet[index_final]