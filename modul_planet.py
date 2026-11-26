


def isplanet():
     print("Du anländer på en isigt planet. När du går ut ur skeppet drar du upp jackan hela vägen på grund av den bitande kylan. ")
     svar = input("Du hittar en fryst kista, vill du öppna den? [ja/nej]").lower()
     if svar == "ja" or svar == "Ja":
        print("Grattis! Du har hittat ett vapen!")
        inventory.append("Isvapen")

     elif svar == "nej" or svar == "Nej":
        print("Synd, du går vidare...")

     else:
        print("Du dog.")
             

def stenplanet():
    print("Du anländer på en bucklig och hård planet. Det är många steniga kullar omkring dig. Plötsligt börjar några av stenarna")
    svar_sten = input("Du hittar en grotta och ser något som lyser. Vill du ta saken? [ja/nej] ").lower()
    if svar_sten == "ja" or svar_sten == "Ja":
        print("Grattis! Du hittade ett lysande vapen")
        inventory.append("stenvapen")

    elif svar_sten == "nej" or svar_sten == "Nej":
        print("Synd, du går vidare...")
    else:
        print("Du dog.")
        
def eldplanet():
    print("Du anländer på en varm och brinnande planet. Akta dig för lavan. En vulkan får utbrott och flera hundra lava fnuttar flyger ut. De tar form.")
    svar_eld = input("Lavafigurerna närmar sig. Vill du försöka fly? [ja/nej]").lower()
    if svar_eld == "ja" or svar_eld == "Ja":
        print("Du går till attack.")
        inventory.append("Isvapen")

    elif svar_eld == "nej" or svar_eld == "Nej":
        print("Du springer därifrån.")

    else:
        print("Du dog")