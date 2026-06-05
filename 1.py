vegetales={
    1:"Maracuyá",
    2:"Pera",
    3:"Cebolla"
}
def AgregaVegetal():
    nombreF=input("Ingrese el nombre del vegetal: ")
    vegetales[list(vegetales.items())[-1][0]+1]=nombreF
def MuestraVegetal():
    for key, value in vegetales.items():
        print(f"{key}.- {value}")
def EliminaVege():
    borrar=int(input("Ingrese el número de la fruta: "))
    vegetales.pop(borrar)
def actualizaVege():


MuestraVegetal()