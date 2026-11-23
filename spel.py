#STORYLINE...

import modul_demo 

# modul_demo.print_slow("Du är den utvalde.")
# modul_demo.print_slow("Universum behöver din hjälp.")
# while True:
#     try:    
#         svar = input("Är du redo? [ja/nej] ")
#         if svar == "Ja" or svar == "ja":
#             modul_demo.print_slow("Nu börjar äventyret. Gör dig redo att rädda universum!")
#             break
#         elif svar == "Nej" or svar == "nej":
#             print("game over")
#             break

#     except:
#         print("Något gick fel.")

modul_demo.print_slow("Du måste göra ett val. Det finns inga bra eller dåliga val, bara konsekvenser. Vilken planet vill du börja på?")
print("[A]: Isplaneten" \
" [B]: Stenplaneten" \
" [C]: Vulkanplaneten")   

def valj_planet():
    svar = input(print("Välj A, B eller C "))
    if svar == "A":
        print("Du anländer på en isigt planet. När du går ut ur skeppet drar du upp jackan hela vägen. ")
        isplanet()

    elif svar == "B":
        print("Du anländer på en bucklig och hård planet. Det är många steniga kullar omkring dig. Plötsligt börjar några av stenarna röra på sig. De rullar ner mot dig, och ställer sig upp och blir stenmonster. De är en meter höga. ")
        stenplanet()

    elif svar == "C":
        print("Du anländer på en varm och brinnande planet. Akta dig för lavan. En vulkan får utbrott och flera hundra lava fnuttar flyger ut. De tar form.")
        eldplanet()
        
    else:
        helvetesplanet()

def helvetesplanet():
    print("Det här är inte okej. Du skickas till helvetet.")

    