import os
def ertekel():
    print("I/A, B:")
    etel_nev = input("\tÉtel neve: ")
    rendelo_neve = input("\tÉtel rendelőjének neve: ")
    ertekeles = int(input("\tÉrtékelés (1-5): "))
    print("I/C:")
    if ertekeles > 5:
        print("\t5 pont feletti értékelés nem elfogadható!")
    elif ertekeles < 0:
        print("\tAz értékelés nem lehet negatív!")
    else:
        print(f"\tKöszönjük az értékelést ({rendelo_neve}, {etel_nev}, {ertekeles})! ")


