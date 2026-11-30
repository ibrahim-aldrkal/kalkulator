# kalkulator

tall1=int(input("skriv inn første tall : "))

opprakjon=input("velge opprakjon +,-,%,/,*, ** : ")

tall2=int(input("skriv inn andre tall : "))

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

else:
    print("feil sorry man")

    
    