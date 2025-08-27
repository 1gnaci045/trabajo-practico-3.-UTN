import random
from statistics import mean, median, mode

# Practico 3
#ejercicio 1 
edad=(int(input("ingrese su edad:")))
if edad >=18:
    print("es mayor de edad")
else:
    print("es menor de edad")

#ejercicio 2 
nota=int(input("ingrese su nota:"))
if nota >=6 and nota ==10:
    print("aprobado")
else:
    print("desaprobado")

#ejercicio 3
numero_par=int(input("!!!!ingrese un numero par!!!!"))
if numero_par % 2==0:
    print("ha ingresado un numero par")
else :
    print("por favor, ingrese un numero par")

#ejercicio 4 
edades=int(input("ingrse su edad, para saber su categoria!!"))
if edades <12  and edades >0 :
    print("niño/a")
elif edades>=12 and edades <18:
    print("adolecentes")
elif edades >=18 and edades <30:
    print("adulto joven")
elif edades >=30 and edades <=100:
    print("adulto")
else:
    print("ingese un valor correcto")

#ejercicio 5
contraseña=input("ingrese una contraseña")
if 8 <= len(contraseña) <=14 :
    print("ha ingresado una contraseña correcta")
else :
    print("por favor, ingrese una contraseña entre 8 y 14 caracteres")

#ejercicio 6 
numeros_randon=[random.randint(1,100) for i in range (50)]
media=mean(numeros_randon)
mediana=median(numeros_randon)
moda=mode(numeros_randon)
print(f"lista de numeros:, {numeros_randon}")
print(f"media: {media}")
print(f"mediana : {mediana}")
print(f"moda :{moda}")
if media > mediana > moda:
    print("la distribucion dada, presenta un sesgo positivo")
elif media < mediana < moda:
    print("la distribucion dada, presenta un sesgo negativo")
elif media == mediana == moda:
    print ("la distribucion dada, no presenta sesgo")
else :
    print("no se puede determinar el sesgo por que hay multiples modas")

#ejercicio 7 
frase=input("ingrese una palabra o frase : ")
if frase [-1].lower() in "aeiou":
    frase= frase + "!"
print(frase)

#ejercicio 8
nombre= input("!ingrese su nombre!  ")
opciones=int(input("ingrese una opcion (1:MAYUSCULAS, 2:minusculas, 3:primera letra mayuscula)"))
if opciones == 1:
    print(nombre.upper())
elif opciones== 2:
    print(nombre.lower())
elif opciones ==3:
    print(nombre.title())
else:
    print("opcion no valida")

#ejercicio 9
terremoto: float=float(input("ingrese la magnitud del terremoto"))
if terremoto>0 and terremoto <2:
    print("muy leve")
elif terremoto >=3 and terremoto < 4:
    print(" leve(ligeramente perceptible)")
elif terremoto >=5 and terremoto< 6:
    print("fuerte (puede causar daños en estructuras)")
elif terremoto>=6 and terremoto<7:
    print("muy fuerte(puede causar daños significativos)")
elif terremoto>=7 and terremoto<10:
    print("extremo (puede causar daños graves a escala)")
else:
    print("fuera de rango")

#ejercicio 10 
hemisferio=input("ingrese su hemisferio (N/S)").upper()
mes= int(input("ingrese el mes (1-12) :"))
dia= int(input("ingrese el dia (1-31)"))
if hemisferio == "N":
    if (mes == 12 and dia >= 21) or (mes in [1,2]) or (mes == 3 and dia <=20):
        estacion= "invierno"
    elif (mes ==3 and dia >= 21) or (mes in [4,5]) or (mes == 6 and dia <= 20):
        estacion= "primavera"
    elif (mes == 6 and dia >= 21) or (mes in [7,8]) or (mes ==9 and dia <= 20):
        estacion= "verano"
    else :
        estacion = "otoño"
elif hemisferio == "S":
    if (mes == 12 and dia >= 21) or (mes in [1,2]) or (mes == 3 and dia <=20):
        estacion= "verano"
    elif (mes ==3 and dia >= 21) or (mes in [4,5]) or (mes == 6 and dia <= 20):
        estacion= "otoño"
    elif (mes == 6 and dia >= 21) or (mes in [7,8]) or (mes ==9 and dia <= 20):
        estacion= "invierno"
    else :
        estacion = "primavera"
else:
    estacion = "hemisferio no valido"

print(f"se encuentra en {estacion}")







    