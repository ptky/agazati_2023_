import random
def sorozatok():
    print("II/A, B, C:")
    lista = []
    for i in range(12):
        szam = random.randint(-10,1000)
        lista.append(szam)
    return lista

def lista_kiirat(lista):
    print("\t",end="")
    for i in range(len(lista)):
        if i == len(lista) - 1:
            print(lista[i])
            print()
        else:
            print(lista[i],end="$")
def paratlanok_szama(lista:list):
    db=0
    for i in range(len(lista)):
        if lista[i] % 2 > 0:
            db+=1
    return db

def konzol_kiir(db):
    print("II/D, E:")
    print(f"\tA páratlanok száma: {db}.")

def faljba_kiir(db):
    with open("eredmeny.txt","w",encoding="utf-8") as f:
        f.write(f"II/F:\n\tA páratlanok száma: {db}.")
        
