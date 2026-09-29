import random
p=[]
f=int(input("cantidad de filas"))
c=int(input("cantidad de columnas"))
tv=int(input("\n tipo de V:" \
             "\n 1. carros "
             "\n 2. motos "))
espacio=None
for i in range(f):
    for j in range(c):
        if p[i][j]==0:
            espacio=(i,j)
            break
        if espacio is None:
            print("no hay espacio")
        elif tv not in (1,2):
            print("tipo de V no valido")
        else:
            l="abcdefghijklmnopqrstuvwxyz"
            if tv==1:
                tipo="carro"
                placa_car=""(random.choice(l, k=3))+str(random.randint(100,999))
            else:
                placa_m=""(random.choice(l, k=3))+str(random.randint(10,99))+(random.choice(l))
                print("Placa:",placa_car)
                print("Placa:",placa_m)
