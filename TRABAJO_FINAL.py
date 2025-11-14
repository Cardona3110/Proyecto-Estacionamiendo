# Proyecto final
# Nicolas Cardona
def menu():
    vehiculos=[]
    opc=1
    tarifas=[0,0]
    factura=1
    prueba=[]
    while opc != 8:
        print(" ")
        print("Menu principal")
        print(" ")
        print("1. Tarifas")
        print("2, Ingresar vehiculo")
        print("3. Buscar vehiculo")
        print("4. Mostrar Registros")
        print("5. Salida de vehiculo")
        print("6. Buscar factura")
        print("7. Cuadre de caja")
        print("8. Salir")
        print(" ")
        opc=int(input("Ingrese una opcion del menu: "))
        if opc==1:
            tarifas= tarifa(tarifas)
        if opc==2:
            vehiculos=ingresar_vehiculo(vehiculos,factura)
            m=len(vehiculos)
            if m==factura:
                factura=factura+1
            
        if opc==3:
            buscar_Menu(vehiculos)
        if opc==4:
            mostrar_registros(vehiculos)
        if opc==5:
            vehiculos=salida_vehiculo(vehiculos,tarifas)
        if opc==6:
            buscar_factura(vehiculos)
        if opc==7:
            cuadre_caja(vehiculos)
        if opc==8:
            print("Cerrando el menu")
        if opc>8 or opc < 0:
            print(" ")
            print("El valor ingresado no corresponde a una opcion del menu")

def tarifa(tarifas):
    opc=1
    while opc != 4:
        print(" ")
        print("1. Ingresar tarifa")
        print("2. Motrar tarifa")
        print("3. Modificar tarifas")
        print("4. Regresar al menu principal")
        print(" ")
        opc=int(input("Ingrese una opcion del menu: "))
        if opc==1:
            if tarifas[0] == 0 or tarifas[1] == 0:
                tarifas=ingresar_tarifa(tarifas)
            else:
                print("Los valores de la tarifa ya fueron ingresados")
                print("Vaya a la opción de modificar tarifas")
        if opc==2:
            mostrar_tarifas(tarifas)
        if opc==3:
            if tarifas[0] != 0 and tarifas[1] != 0:
                tarifas=modificar_tarifas(tarifas)
            else:
                print("Alguno de los valores de tarifa no ha sido ingresado")
        if opc==4:
            print("Cerrando el menu de tarifas")
        if opc>4 or opc < 0:
            print(" ")
            print("El valor ingresado no corresponde a una opcion del menu")
    return tarifas


def ingresar_tarifa(tarifas):
    opc=1
    while opc != 3:
        print(" ")
        print("1. Ingresar tarifa de automovil")
        print("2. Ingresar tarifa de motocicleta")
        print("3. Regresar al sudmenu tarifas")
        print(" ")
        opc=int(input("Ingrese una opcion del menu: "))
        if opc==1:
            print(" ")
            n=int(input("Ingrese el valor a cobrar por minuto para automoviles: "))
            tarifas[0]=n
        if opc==2:
            print(" ")
            n=int(input("Ingrese el valor a cobrar por minuto para motocicletas: "))
            tarifas[1]=n
        if opc==3:
            print("Volviendo al menu de tarifas")
        if opc>3 or opc<0:
            print(" ")
            print("El valor ingresado no corresponde a una opcion del menu")
    return tarifas

def mostrar_tarifas(tarifas):
    print(" ")
    print("Valor por minuto auto",tarifas[0])
    print("Valor por minuto moto",tarifas[1])
def modificar_tarifas(tarifas):
    opc=1
    while opc != 3:
        print(" ")
        print("1. Modificar tarifa de automovil")
        print("2. Modificar tarifa de motocicleta")
        print("3. Regresar al sudmenu tarifas")
        print(" ")
        opc=int(input("Ingrese una opcion del menu: "))
        if opc==1:
            print(" ")
            tarifas[0]=int(input("Ingrese el valor a cobrar por minuto para automoviles: "))
        if opc==2:
            print(" ")
            tarifas[1]=int(input("Ingrese el valor a cobrar por minuto para motocicletas: "))
        if opc==3:
            print("Volviendo al menu de tarifas")
        if opc>3 or opc<0:
            print(" ")
            print("El valor ingresado no corresponde a una opcion del menu")
    return tarifas
def ingresar_vehiculo(vehiculos,factura):
    vehiculo=[]
    n=" "
    print(" ")
    tipo_vehiculo=input("ingrse el tipo de vehiculo a(automovil) , m(moto): ")
    if tipo_vehiculo!="a" and tipo_vehiculo !="m":
        print(" ")
        print("A ingreado una informacion erronea")
        return vehiculos
    numero_placa=input("Ingrese el numero de la placa: ")
    s=len(vehiculos)
    if s!=0:
        for i in range(0,s):
            if numero_placa==vehiculos[i][1] and vehiculos[i][4]==" ":
                print(" ")
                print("Este vehiculo todavia se encuentra en el estacionamiento")
                return vehiculos
    if len(numero_placa)!=6:
        print(" ")
        print("El numero de placa debe constar de tres caracteres")
        return vehiculos
    hora_ingreso=int(input("Ingrese la hora actual en formato(24 horas ) hhmm: "))
    hora_correcta = validar_hora(hora_ingreso)
    if hora_correcta == False:
        print(" ")
        print("El dato de la hora es erroneo")
        return vehiculos
    nombre_cliente=input("Ingrese el nombre del cliente: ")
    vehiculo.append(factura)
    vehiculo.append(numero_placa)
    vehiculo.append(tipo_vehiculo)
    vehiculo.append(hora_ingreso)
    vehiculo.append(n)
    vehiculo.append(nombre_cliente)
    vehiculo.append(n)
    vehiculo.append(n)
    vehiculos.append(vehiculo)
    return vehiculos
def validar_hora(hora):
    x = hora // 100
    y = hora % 100
    bandera = True
    if(hora < 0):
        bandera = False
    if(x > 23):
        bandera = False
    if(y > 59):
        bandera = False
    return bandera
    
def buscar_Menu(vehiculos):
    opc=1
    while opc != 3:
        print(" ")
        print("1. Buscar motos")
        print("2. Buscar automoviles")
        print("3. Regresar al menu principal")
        print(" ")
        opc=int(input("Ingrese una opcion del menu: "))
        if opc==1:
            print(" ")
            placa=input("Ingrese el numero de la placa: ")
            bandera = buscar_vehiculo(vehiculos, placa, "m")
            if bandera==False:
                print(" ")
                print("Vehiculo no encontrado en la base de datos")

            
        if opc==2:
            print(" ")
            placa=input("Ingrese el numero de la placa: ")
            bandera = buscar_vehiculo(vehiculos, placa, "a")
            if bandera==False:
                print(" ")
                print("Vehiculo no encontrado")
        if opc==3:
            print("Saliendo del menu de buscar vehiculo")
        if opc>3 or opc<0:
            print(" ")
            print("El valor ingresado no corresponde a una opcion del menu")
def buscar_vehiculo(vehiculos, placa, tipo):
    for i in range (0, len(vehiculos)):
        if placa==vehiculos[i][1] and vehiculos[i][2]==tipo:
            print(" ")
            print("Factura No:",vehiculos[i][0])
            print("Placa:",vehiculos[i][1])
            if tipo == "m":
                print("Tipo de vehiculo: moto")
            if(tipo == "a"):
                print("Tipo de vehiculo: automovil")
            print("Hora de Ingreso:",vehiculos[i][3])
            print("Hora de salida:",vehiculos[i][4])
            print("Nombre:",vehiculos[i][5])
            print("Numero minutos:",vehiculos[i][6])
            print("Total:",vehiculos[i][7])
            return True
    return False
    
def mostrar_registros(vehiculos):
    opc=1
    while opc != 3:
        print(" ")
        print("1. Mostrar todos los automoviles")
        print("2. Motrar todas las motocicletas")
        print("3. Regresar al menu principal")
        print(" ")
        opc=int(input("Ingrese una opcion del menu: "))
        if opc==1:
            print(" ")
            print("Tipo de busqueda: AUTOMOVILES")
            print("FACTURA   PLACA   INGRESO   SALIDA   MINUTOS   TOTAL")
            for i in range (0,len(vehiculos)):
                if vehiculos[i][2]=="a":
                    print(vehiculos[i][0],"       ",vehiculos[i][1],"",vehiculos[i][3],"    ",vehiculos[i][4],"   ",vehiculos[i][6],"     ",vehiculos[i][7])
        if opc==2:
            print("Tipo de busqueda: MOTOCICLETAS")
            print("FACTURA   PLACA   INGRESO   SALIDA   MINUTOS   TOTAL")
            for i in range (0,len(vehiculos)):
                if vehiculos[i][2]=="m":
                    print(vehiculos[i][0],"       ",vehiculos[i][1],"",vehiculos[i][3],"    ",vehiculos[i][4],"   ",vehiculos[i][6],"     ",vehiculos[i][7])
        if opc==3:
            print("Volviendo al menu principal")
        if opc>3 or opc<0:
            print(" ")
            print("El valor ingresado no corresponde a una opcion del menu")
def salida_vehiculo(vehiculos,tarifas):
        print(" ")
        tipo=input("Ingrese el tipo de vehiculo a(auto) , m(moto): ")
        if tipo!="a" and tipo!="m":
            print(" ")
            print("El dato del tipo de vehiculo no es valido")
            return vehiculos
        placa=input("Ingrese la placa del vehiculo: ")
        hora_salida=int(input("Ingrese la hora de salida: "))
        hora_correcta = validar_hora(hora_salida)
        if hora_correcta == False:
            print(" ")
            print("El dato de la hora es erroneo")
            return vehiculos
        cont=0
        bandera=False
        for i in range(0,len(vehiculos)):
            if placa==vehiculos[i][1] and tipo==vehiculos[i][2]:
                if hora_salida>vehiculos[i][3]:
                    vehiculos[i][4]=hora_salida
                    s=vehiculos[i][3]
                    while s<hora_salida:
                        s=s+1
                        if s%100==60:
                            s=s+100
                            s=s-60
                        cont=cont+1
                    vehiculos[i][6]=cont
                    if tipo=="a":
                        vehiculos[i][7]=vehiculos[i][6]*tarifas[0]
                    if tipo=="m":
                        vehiculos[i][7]=vehiculos[i][6]*tarifas[1]
                    print(" ")
                    print("Factura no:",vehiculos[i][0])
                    print("Placa:",vehiculos[i][1])
                    print("Vehiculo tipo:",vehiculos[i][2])
                    print("Hora de salida:",vehiculos[i][4])
                    print("Numero de minutos:",vehiculos[i][6])
                    print("Total a pagar:",vehiculos[i][7])
                    bandera=True

                else:
                    print(" ")
                    print("La hora ingresada es erronea")
                bandera=True
        if bandera==False:
            print(" ")
            print("El vehiculo no a sido encontrado compruebe los datos y vuelva a intentarlo")
        return vehiculos
def buscar_factura(vehiculos):
    print(" ")
    n=int(input("Ingrese el numero de la factura que desea bucar: "))
    bandera=False
    for i in range(0,len(vehiculos)):
        if vehiculos[i][0]==n:
            print(" ")
            print("Factura No:",vehiculos[i][0])
            print("Placa:",vehiculos[i][1])
            if vehiculos[i][2]=="a":
                print("Tipo de vehiculo: automovil")
            else:
                print("Tipo de vehiculo: moto")
            print("Hora de Ingreso:",vehiculos[i][3])
            print("Hora de salida:",vehiculos[i][4])
            print("Nombre:",vehiculos[i][5])
            print("Numero minutos:",vehiculos[i][6])
            print("Total:",vehiculos[i][7])
            bandera=True
    if bandera==False:
        print(" ")
        print("Factura no encontrada")

def cuadre_caja(vehiculos):
    suma=0
    suma_auto=0
    suma_moto=0

    for i in range(0,len(vehiculos)):
        if vehiculos[i][2]=="m" and vehiculos[i][6]!=" ":
            suma_moto=suma_moto+vehiculos[i][7]
    for j in range(0,len(vehiculos)):
        if vehiculos[j][2]=="a" and vehiculos[j][6]!=" ":
            suma_auto=suma_auto+vehiculos[j][7]
    suma = suma_auto +suma_moto
    print(" ")
    print("El total de dinero de todos los vehiculos:",suma)
    print("El total de dinero de todos los automoviles:",suma_auto)
    print("El total de dinero de todas las motocicletas:",suma_moto)


menu()
