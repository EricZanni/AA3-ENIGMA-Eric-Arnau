# AA1.2-ENIGMA-Eric-Arnau

# Màquina Enigma Simulada (Projecte Python)

## 1. Introducció:

Aquest projecte és una simulació de la màquina de xifratge Enigma utilitzada durant la Segona Guerra Mundial. Utilitza tres rotors personalitzables i simula el seu moviment per xifrar i desxifrar missatges.

El programa iniciarà el bucle del menú principal.

- Configuració Inicial del Rotor (Fitxers .txt): Cada rotor té el seu fitxer.txt (per exemple rotor1.txt...)

- Cablejat (cablejat): Cada fitxer dels rotors té les 26 lletres de l'alfabet en un ordre aleatori (han d'haver les 26 lletres i cap s'ha de repetir)

Posició de Salt (notch): A més cadascun han de tenir la lletra (una sola lletra, A-Z) que farà que el rotor següent es mogui.

Exemple de Rotor1.txt:

    QWERTYUIOPLKJHGFDSAZXCVBNM  <-- Cablejat

    A <-- Notch (salta a la lletra 'A')


- Opcions del Menú Principal: Quan s'inicia el programa, l'usuari veurà el següent menú:

  1. Xifrar missatge: L'usuari introdueix un missatge per xifrar.
  2. Desxifrar missatge: L'usuari introdueix un missatge xifrat per desxifrar.
  3. Editar rotors: Obre un altre menú de configuració pels rotors, per si vol canviar el cablejat o el notch d'algun fitxer.
  4. Sortir: Surt del programa.

## 1. Xifrar missatge: 

Aquesta opció executa els passos següents:

- Configuració Inicial: Demana a l'usuari les tres posicions inicials (una lletra de la A a la Z per a cada rotor). Aquesta és la clau de xifratge, ja que una combinació de lletres diferent dona un xifratge diferent. 
- Neteja del missatge:

  - Es converteix a majúscules.
  - S'eliminen els espais i caràcters especials. 
  - Els accents es substitueixen per la seva versió sense accent.

- Procés de Xifratge: Per cada lletra del missatge netejat, es segueix el procés que fa l'Enigma:

  · Els rotors es mouen (comprovant els Notch).
  · La lletra passa pels rotors 1, 2 i 3.
  · Sortida: El resultat xifrat s'agrupa de cinc en cinc i es guarda automàticament al fitxer Xifrat.txt.

## 2. Desxifrar missatge: 

Aquesta opció és idèntica a la de xifrar missatge, però amb dues diferències:

- Posicions lletres: És obligatori introduir les mateixes posicions inicials que es van utilitzar per xifrar el missatge.
- Direcció inversa: Per cada lletra, el desxifratge es realitza invertint el camí pel qual passa el senyal (passant de rotor 3 a 2 a 1).

## 3. Editar Rotors:

Aquesta opció permet modificar de forma permanent les configuracions dels fitxers .txt:

- Selccionar: L'usuari tria quin rotor vol modificar (pot triar tots a l'hora).
- Canvi de cablejat: Es demana el nou cablejat.
- Canvi de notch: Es demana la nova lletra Notch.


