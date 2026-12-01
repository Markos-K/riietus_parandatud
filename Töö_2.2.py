nimi = input("Sisesta oma nimi: ").strip()
if not nimi.isalpha():
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"
nimi.capitalize()

try:
    temp = float(input("Mitu kraadi on õues? "))
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip()

if temp < 5:
    riided = "soe jope ja müts"
elif temp < -10:
    riided = "talvejope, müts ja kindad"
elif temp < 15:
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah":
    vihmavari = "ja vihmavari"
else:
    vihmavari = ""

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided} {vihmavari}.")

if temp >= 25 and vihm == "ei":
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")

