#Kiosko 1.

print("Bienvenido al kiosko patita suave!")
nombre=input("Cliente: ").strip()
while nombre == "" or not nombre.isalpha():
    print("Error: ingresa un nombre no vacio y solo con letras ")
    nombre=input("Ingresa tu nombre: ").strip()
print(f"Un gusto {nombre}! ")

cantidad=(input(f"{nombre}, ingresa la cantidad de productos "))
while not cantidad.isdigit() or int(cantidad) == 0:
    cantidad=(input(f"{nombre}, se vende unicamente por unidad, ingrese cuantas unidades quiere")) 
cantidad=int(cantidad)

total_sin_descuento=0
total_con_descuento=0
for i in range (1, cantidad+1):
    precio=input(f"Producto {i} - Precio:  ").strip()

    while not precio.isdigit() or int(precio) <= 0:
        precio=(input(f" {nombre}, solo recibimos precios con numeros enteros, ingrese precio: "))
    precio=int(precio)
    total_sin_descuento+=precio
    descuento=input("Descuento con tarjeta: (S/N) ").upper() 
    while descuento.upper() != "S" and descuento.upper() != "N":
        descuento=input("Responda solo con S o N )").upper()
    if descuento.upper() == "S":
         precio_con_descuento=precio*0.9
         total_con_descuento+=precio_con_descuento
         
    else: 
        total_con_descuento+=precio
        print("Entonces no tiene descuento")

ahorro=total_sin_descuento-total_con_descuento
promedio=total_con_descuento/cantidad
print(f"Cliente: {nombre}")
print(f"El total sin descuento es ${total_sin_descuento:.2f}")
print(f"El total con descuento es ${total_con_descuento:.2f}") 
print(f"El ahorro total es ${ahorro:.2f}")
print(f"El promedio es ${promedio:.2f}")




#############################################
#2. Acceso al campus 

print("Bienvenido al campus, a continuacion ingrese su usuario y contraseña, maximo 3 intentos")
usuario_correcto="alumno"
contraseña_correcta="python123"

for i in range(3):
    print(f"Intento {i+1}/3")
    usuario=input("Usuario: ")
    contraseña=input("Contraseña: ")
    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        print("Acceso permitido")
        break
    else:
        if i < 2:
            print("Error, credenciales invalidas")
        else:
            print("Bloqueado")

if usuario==usuario_correcto and contraseña==contraseña_correcta:
    while True:
        opcion=input("Menu: 1-Ver estado de inscripcion  2-Cambiar clave  3-Mostrar mensaje motivacional  4-Salir  ")
        if not opcion.isdigit():
            print("Ingrese un digito valido")
            continue
            
        opcion=int(opcion)
        if opcion < 1 or opcion > 4:
            print("Error: ingrese un digito valido: ")
        elif opcion == 1:
            print("Inscripto")
        elif opcion == 2:
            contraseña_nueva=input("Ingrese nueva contraseña (minimo 6 caracteres): ")
            if len(contraseña_nueva) >=6:
                print("Contraseña actualizada")
                contraseña_correcta=contraseña_nueva
            else:
                print("Error: minimo 6 caracteres")
        
        elif opcion == 3:
            print("Aunque el codigo te tire error segui intentando, que vos podes resolverlo <3")
        elif opcion == 4: 
            print("Cerrando sesion...")
            print("...")
            print("Sesion cerrada, nos vemos pronto")
            break




#############################################
#3.Agenda de turnos

print("Bienvenido a la agenda de turnos")
nombre_operador=input("Ingrese su nombre:  ")

lunes1= ""
lunes2= ""
lunes3= "" 
lunes4= ""
martes1= ""
martes2= ""
martes3=""
opcion = ""

while opcion != "5":
    print("MENU")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion= input("Elija opcion nombrando su numero: ")
    if opcion == "1":
        dia=input("Turnos disponibles a-lunes y b-martes, seleccione a/b: ")
        nombre=input("Ingrese el nombre del paciente para el turno:  ")
        if dia == "a":
             if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Ese paciente ya tiene turno")
             elif lunes1 == "":
                lunes1 = nombre
             elif lunes2 == "":
                lunes2 = nombre
             elif lunes3 == "":
                lunes3 = nombre
             elif lunes4 == "":
                 lunes4 = nombre
             else: 
                print("No hay turnos disponibles")
        elif dia == "b":
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ese paciente ya tiene turno")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("No hay turnos disponibles")
        else:
            print("Error: opcion invalida, debe elegir a o b")
    elif opcion == "2":
        dia = input("Cancelar turno: a-Lunes o b-Martes:  ")
        nombre = input("Ingrese el nombre del paciente asignado a ese turno:   ")
        if dia == "a":
            if nombre == lunes1:
                 lunes1 = ""
            elif nombre == lunes2:
                lunes2 = ""
            elif nombre == lunes3:
                lunes3 = ""
            elif nombre == lunes4:
                lunes4 = ""
            else:
                print("No se encontro ese turno")
                continue
            print("Turno cancelado")
        elif dia == "b":
            if nombre == martes1:
                martes1 = ""
            elif nombre == martes2:
                martes2 = ""
            elif nombre == martes3:
                martes3 = ""
            else:
                print("Error: opcion valida")
    elif opcion == "3":
        dia=input("Seleccione que agenda quiere ver: a-lunes o b-martes. Seleccione a o b  ")
        if dia == "a":
            print("Agenda Lunes:")
            if lunes1 != "":
                print("Turno 1: ", lunes1)
            else:
                print("Turno 1: (LIBRE)")
            if lunes2 != "":
                print("Turno 2: ", lunes2)
            else:
                print("Turno 2: (LIBRE)")
            if lunes3 != "":
                print("Turno 3: ", lunes3)
            else:
                print("Turno 3: (LIBRE)")
            if lunes4 != "":
                print("Turno 4: ", lunes4)
            else:
                print("Turno 4: (LIBRE)")
        if dia == "b":
            if martes1 != "":
                print("Turno 1: ", martes1)
            else:
                print("Turno 1: (LIBRE)")
            if martes2 != "":
                print("Turno 2: ", martes2)
            else:
                print("Turno 2: (LIBRE)")
            if martes3 != "":
                print("Turno 3: ", martes3)
            else:
                print("Turno 3: (LIBRE)")  
                
    elif opcion == "4":
        lunes_ocupados = 0
        lunes_libres = 0
        martes_ocupados = 0
        martes_libres = 0 

        if lunes1 != "":
            lunes_ocupados += 1
        else:
            lunes_libres += 1
        if lunes2 != "":
            lunes_ocupados += 1
        else:
            lunes_libres += 1
        if lunes3 != "":
            lunes_ocupados += 1
        else:
            lunes_libres += 1
        if lunes4 != "":
            lunes_ocupados += 1
        else:
            lunes_libres += 1

        if martes1 != "":
            martes_ocupados += 1
        else:
            martes_libres +=1
        if martes2 != "":
            martes_ocupados += 1
        else:
            martes_libres +=1
        if martes3 != "":
            martes_ocupados += 1
        else:
            martes_libres +=1
        print("Resumen general:")
        print("Lunes Ocupados:", lunes_ocupados, "Libres:", lunes_libres)
        print("Martes ocupados: ",martes_ocupados, "Libres:", martes_libres)

        if lunes_ocupados > martes_ocupados:
            print("El dia con mas turnos es el lunes")
        elif martes_ocupados > lunes_ocupados:
            print("El dia con mas turnos es el martes")
        else:
            print("Ambos dias tienen la misma cantidad de turnos")
    elif opcion == "5":
        print("Sistema cerrado")
        break



#########################################################
#4.Escape Room

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
intento = 0

print("Bienvenido")
nombre=input("Nombre del agente: ").strip()
while nombre == "" or not nombre.isalpha():
    print("Error: ingresa un nombre no vacio y solo con letras ")
    nombre=input("Ingresa nombre del agente: ").strip()
print(f"Agente: {nombre} ")
print(f"Agente {nombre}, tenemos una boveda con 3 cerraduras. Si abris las 3 cerraduras antes de quedarte sin energia o sin tiempo, ganas")
print("Energia = 100")
print("Tiempo = 12")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print("Menu: ")
    print("1. Forzar cerradura   (costo: -20 energia, -2 tiempo)")
    print("2.Hackear panel   (costo: -10 energia, -3 tiempo)")
    print("3.Descansar   (costo: +15 energia (max 100), -1 tiempo; si alarma ON: -10 energia extra)")
    opcion=input("Elije una accion agente, coloca un numero valido 1, 2 o 3: ")
    if cerraduras_abiertas == 3:
        print("VICTORIA")
    elif energia <= 0 or tiempo <= 0:
        print("DERROTA")
    elif alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("El sistema se bloqueo. DERROTA")
        break

    while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3"):
        opcion = input("Error, elegi 1, 2 o 3:  ")
    if opcion == "1":
        energia = energia - 20
        tiempo = tiempo -2
        forzar_seguidas += 1
        print("Energia:", energia, "Tiempo:", tiempo)
        if forzar_seguidas == 3:
            alarma = True
            print("Alarma activada. cerradura trabada")
        else:
            if energia < 40:
             intento=(input("Coloca un numero: 1, 2, 3: "))
             while not intento.isdigit() or (intento != "1" and intento != "2" and intento != "3"):
                 intento = input("Error, elegi 1, 2 o 3:  ")
            if intento == "3":
                alarma = True
                print("Se activo la alarma")
            else:
                cerraduras_abiertas += 1
                print("Se desbloqueo una cerradura!")
        if cerraduras_abiertas == 3:
         print("VICTORIA")
         break
    elif opcion == "2":
        energia = energia -10
        tiempo = tiempo -3
        forzar_seguidas = 0
        print("Energia:", energia, "Tiempo:", tiempo)
        print("Iniciando hackeo...")
        print("...")
        for i in range (4):
            print("Hackeando paso", i + 1)
            codigo_parcial += "A"
            print("Codigo parcial: ", codigo_parcial)
            if len(codigo_parcial) >=8 and cerraduras_abiertas <3:
                cerraduras_abiertas += 1
                codigo_parcial = ""
                print("Se desbloqueo una cerradura!")
        if cerraduras_abiertas == 3:
         print("VICTORIA")
         break
    elif opcion == "3":
        print("Energia:", energia, "Tiempo:", tiempo)
        energia = energia + 15
        tiempo = tiempo -1
        forzar_seguidas = 0
        if alarma == True:
            energia = energia -10


###########################################################################
#4.Gladiador

nombre_gladiador=input("Ingrese el nombre del gladiador: ")
while not nombre_gladiador.isalpha():
    print("Error: solo se permiten letras")
    nombre_gladiador=input("Ingrese el nombre del gladiador: ").strip().upper()
print(nombre_gladiador)
print("==========INICIO DEL COMBATE==========")
print(f"{nombre_gladiador} (HP:100) vs Enemigo legendario (HP: 100) // pociones: 3")
vida_gladiador=100
vida_enemigo=100
pociones_vida=3
danio_base_gladiador=15
danio_base_enemigo=12
turno_gladiador= True

while vida_enemigo > 0 and vida_gladiador > 0:
    if turno_gladiador:
        print("Turno Gladiador")
        print(f"El enemigo tiene {vida_enemigo} puntos de vida")
        print(f"Te quedan {pociones_vida} pociones vida")
        print(f"{nombre_gladiador} tu vida es {vida_gladiador}")
    while True:
        print("1.Ataque Pesado")
        print("2.Rafaga Veloz")
        print("3.Curar")
        opcion=input("Elegi una opcion de accion utilizando 1, 2 o 3: ").strip()
        while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3"):
            opcion=input("ERROR: Debe elegir una opcion valida, 1, 2 o 3").strip()

        match opcion:
            case "1":
                danio=danio_base_gladiador
                if vida_enemigo < 20 :
                    danio=danio*1.5
                vida_enemigo=vida_enemigo-danio
                print(f"Atacaste al enemigo por {danio}")
                break
            case "2":
                for i in range(3):
                    vida_enemigo=vida_enemigo-5
                    print("RAFAGA VELOZ! atacaste al enemigo por 5 de daño ")
                break 
            case "3":
                if pociones_vida>0:
                    vida_gladiador=vida_gladiador+30
                    pociones_vida=pociones_vida-1
                    print("Curacion activada +30 de vida ")
                    break
                else:
                    print("No quedan pociones")
                    print("Perdiste el turno")
                break
    if vida_enemigo > 0:
        vida_gladiador = vida_gladiador - danio_base_enemigo
        print("¡El enemigo legendario te atacó por 12 puntos de daño!")
        turno_gladiador = True        
if vida_gladiador > 0:
        print(f"Victoria! {nombre_gladiador} ha ganado la batalla!")
elif vida_gladiador <= 0:
        print(f"Derrota! {nombre_gladiador} has caido en combate.")


        