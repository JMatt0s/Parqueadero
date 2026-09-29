import random 
import datetime
p=[]
vehiculos={}
facturas=[]
tarifa_car=3500
tarifa_m=2000
recaudo_car=0
recaudo_m=0
f=int(input("Cantidad de filas: "))
c=int(input("Cantidad de columnas: "))
for i in range(f):
    p.append([])
    for j in range(c):
        dato=random.randint(0,70)
        p[i].append(dato)
print(p)
while True:
    print("\n ### menu matrices ###")
    print("1. Alistar parqueadero.")
    print("2. Mostrar parqueadero.")
    print("3. mostrar tipo de V ")
    print("4. Ingreso de vehiculo. ")
    print("4. Salida de vehiculo.")
    print("5. arquero de caja")
    print("6. ")
    
    op=int(input("ingrese su opcion: "))
    match op:
        case 1:
            print("alistado parqueadero")
            for i in range(f):
                for j in range(c):
                    p[i][j]=0
        case 2:
            print("mostrar parqueadero")
            for i in range(f):
                for j in range(c):
                    if p[i][j]==0:
                        print("l", end="\t")
                    else:
                        print("x", end="\t")
                print()
            def parqueadero(f,c):
             return [[0 for _ in range(c)] for _ in range(f)]
            def tablero(p):
                print("parqueadero")
                for i in range(f):
                    for j in range(c):
                        if p[i][j]==0:
                            print(" L ", end=" ")
                        else:
                            print(" X ", end=" ")
                    print()
                    f=int(input("Cantidad de filas"))
                    c=int(input("Cantidad de columnas"))
                    p=parqueadero(f,c)
                    tablero(p)
            
        case 3:
            tv=int(input("\ntipo de vehiculo: " \
            "\n1. carro"
            "\n2. moto"
            "\ningrese tipo de V: "))
            espacio=None
            for i in range(f):
                for j in range(c):
                    if p[i][j]==0:
                        espacio=(i,j)
                        break
                if espacio is not None:
                    break
            if espacio is None:
                print("No hay espacios disponibles.")
            elif tv not in (1,2):
                print("Tipo de vehiculo no valido.")
            else:
                letras="abcdefghijklmnopqrstuvwxyz"
                if tv==1:
                    tipo="carro"
                    placa_generada="".join(random.choices(letras, k=3))+str(random.randint(100,999))
                else:
                    tipo="moto"
                    placa_generada="".join(random.choices(letras, k=3))+str(random.randint(10,99))+random.choice(letras)
                while placa_generada in vehiculos:
                    placa_generada="".join(random.choices(letras, k=3))+str(random.randint(100,999))
                fila,columna=espacio
                p[fila][columna]=1
                vehiculos[placa_generada]={
                    "tipo":tipo,
                    "entrada":,
                    "fila":fila,
                    "columna":columna
                }
                print("Vehiculo ingresado.")
                print("Placa:",placa_generada)
                print("Hora de ingreso:",vehiculos[placa_generada]["entrada"].strftime("%d-%m-%a %H:%M:%S"))
        case 4:
            placa_salida=input("Placa del vehiculo que sale: ").strip().lower()
            vehiculo=vehiculos.get(placa_salida)
            if vehiculo is None:
                print("No se encontro un vehiculo activo con esa placa.")
            else:
                salida=datetime.now()
                segundos=(salida-vehiculo["entrada"]).total_seconds()
                horas=max(1,int((segundos+3599)//3600))
                tarifa=tarifa_car if vehiculo["tipo"]=="carro" else tarifa_m
                total=horas*tarifa
                p[vehiculo["fila"]][vehiculo["columna"]]=0
                del vehiculos[placa_salida]
                if vehiculo["tipo"]=="carro":
                    recaudo_car+=total
                else:
                    recaudo_m+=total
                facturas.append({"placa":placa_salida,"tipo":vehiculo["tipo"],"horas":horas,"total":total})
                print("Factura de",vehiculo["tipo"])
                print("Placa:",placa_salida)
                print("Hora de ingreso:",vehiculo["entrada"].strftime("%Y-%m-%d %H:%M:%S"))
                print("Hora de salida:",salida.strftime("%Y-%m-%d %H:%M:%S"))
                print("Tiempo cobrado:",horas,"hora(s)")
                print("Total a pagar: $",total)
                print("Espacio liberado.")
            
        case 5:
            print("Arqueo de caja")
            print("Vehiculos cobrados:",len(facturas))
            print("Recaudo por carros: $",recaudo_car)
            print("Recaudo por motos: $",recaudo_m)
            print("Total recaudado: $",recaudo_car+recaudo_m)
