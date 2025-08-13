"""Este codigo es un programa de calculadora básica la cual hemos usado funciones 
   en el codigo para un mejor manejo y ejecución del mismo, asi tambien como importamos el
   modulo os de Windows para limpiar el codigo. Este codigo fue hecho por: Japhet Oliva
   el día sábado, uno de junio de dos mil veinticinco a las trece y treinta y siete minutos."""

import os#importar modulo os para limpiar el codigo
 
def limpiar_consola():#funcion para limpiar consola
   if os.name  == 'nt':#función que limpia la consola solo si se está ejecutando en Windows
       os.system('cls')#función limpia la consola solo si se está ejecutando en Windows
 
def DATOS():#funcion para almacenar datos
    num1 = int(input("ingresa el numero:")) #ingreso de datos para el codigo
    num2 = int(input("ingresa el numero:")) #ingreso de datos para el codigo   
    return num1, num2#devolver una funcion en el codigo
 
def SUMA():#funsion de suma
    print("SUMA")#mostrar suma
    num1, num2 = DATOS()#datos de la funsion a ingresar
    resultado = num1 + num2#funcion a ejecutar 
    print(f"\nresultado: {num1} + {num2} = {resultado}")#mostrar el resultado 
    input("precione enter para continuar....")#precione un tecla para regresar al menu
 
def RESTA():#funsion de resta
    print("RESTA")#mostrar resta
    num1, num2 = DATOS()#datos de la funsion a ingresar
    resultado = num1 - num2#funcion a ejecutar 
    print(f"\nresultado: {num1} - {num2} = {resultado}")#mostrar el resultado 
    input("precione enter para continuar....")#precione un tecla para regresar al menu
 
def MULTIPLICACION():
    print("MULTIPLICACION")
    num1, num2 = DATOS()#datos de la funsion a ingresar
    resultado = num1 * num2#funcion a ejecutar
    print(f"\nresultado: {num1} * {num2} = {resultado}")#mostrar el resultado
    input("precione enter para continuar....")#precione un tecla para regresar al menu
 
 
while+ True:#ciclo while
    limpiar_consola#llamar a la funcion limpiar
    print("selecionar opcion:")#seleccionar opcion
    print("1. suma")#opcion 1
    print("2. restar")#opcion 2
    print("3. multiplicacion")#opcion 3
    print("4. salir")#opcion 4
    opcion = input("ingrese el numero de la opcion deseada: ")#ingresar datos
 
    if opcion =='1':#opcion 1 selecionada 
       SUMA()#funcion seleccionada
    elif opcion =='2':#opcion 2 selecionada 
        RESTA()#funcion seleccionada  
    elif opcion =='3':#opcion 4 selecionada 
        MULTIPLICACION()#funcion seleccionada
    elif opcion =='4':    #opcion 5 selecionada 
        print("\nSalien del sistema ... ¡HASTA LUEGO!")#mensaje a mostrar
        break#pausa en el code
    else:#no cumple la condicion
          ("opcion no valida.")#opcion no valida