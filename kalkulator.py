# kalkulator

bruker_vil_fortsette = True
gjenbruke ="nei"
tall_fortsette = 0
historikk = []
def vis_historikk():
    for regnestykke in historikk:
        print(regnestykke)
def beregn(tall1,tall2, opprakjon):
    if opprakjon == "+":
         return tall1 +tall2
    
    elif opprakjon == "-":
         return tall1 -tall2

    elif opprakjon == "*":
         return tall1 *tall2

    elif opprakjon == "/":
         if tall2 == 0:
             return "kan ikke dele på null"
         return tall1 /tall2

    elif opprakjon == "**":
         return tall1 **tall2

    elif opprakjon == "%":
         return tall1 *tall2 / 100
        

    
    
while(bruker_vil_fortsette):
    if gjenbruke=="nei":
        tall1=float(input("skriv inn første tall : "))  
    else:
        tall1 = totalen
        print("Tall 1 = ", totalen)  

    opprakjon=input("velge opprakjon +,-,%,/,*, ** : ")

    tall2=float(input("skriv inn andre tall : "))

    svar = beregn(tall1, tall2, opprakjon)

    if svar =="kan ikke dele på null" or svar is None:
        print("ugyldig utregning")
        continue

    totalen = svar
    print(tall1, opprakjon, tall2, "=", totalen)
    historikk.append (f"{tall1} {opprakjon} {tall2} = {totalen}")


    print("1. vis historikk")
    print("2. tøm historikk")
    print("3. fortsette")
    valg =input("velg 1, 2 eller 3: ")

    if valg=="1":
        vis_historikk()
    elif valg == "2":
        historikk.clear()
        print("historikken er tømt")




    bruker=input("vil du fortsette=")
    if bruker=="nei":
        bruker_vil_fortsette=False
    else:
        bruker_vil_fortsette=True


    if bruker_vil_fortsette==True:

       gjenbruke =input("fortsette med forrige svar? ja/nei: ")
    

  
        



    