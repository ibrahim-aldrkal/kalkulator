# kalkulator

bruker_vil_fortsette = True

while(bruker_vil_fortsette):
    tall1=float(input("skriv inn første tall : "))

    opprakjon=input("velge opprakjon +,-,%,/,*, ** : ")

    tall2=float(input("skriv inn andre tall : "))

    if opprakjon=="+":
        totalen = tall1+tall2
        print(tall1,"+",tall2,"=",totalen )

    elif opprakjon=="-":
        totalen = tall1-tall2
        print(tall1,"-",tall2,"=",totalen )

    elif opprakjon=="**":
        totalen = tall1**tall2
        print(tall1,"**",tall2,"=",totalen )

    elif opprakjon=="*":
        totalen = tall1*tall2
        print(tall1,"*",tall2,"=",totalen )

    elif opprakjon=="%":
            totalen = (tall1*tall2)/100
            print(tall1,"%",tall2,"=",totalen )
    

    else:
        print("feil sorry man")

    bruker=input("vil du fortsette")
    if bruker=="nei":
        bruker_vil_fortsette=False
    else:
        bruker_vil_fortsette=True

    fortsette=input("fortsette med forrige svar? j/n: ")
    if fortsette ==


    