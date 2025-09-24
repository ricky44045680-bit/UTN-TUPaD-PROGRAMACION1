#Ejercicio 1
print("Hola Mundo")


#Ejercicio 2
nombre = input("Ingrese su nombre:")
print (f"Hola {nombre}") 

#Ejercicio 3
nombre = input(f"Ingrese su nombre:")
apellido = input(f"Ingrese su apellido:")
edad = input(f"Ingrese su edad:")
lugar = input(f"ingrese su lugar de residencia:")

print (f"Soy {nombre},{apellido},{edad},{lugar}")

#Ejercicio 4
radio = float(input("Ingrese el radio del circulo"))
import math
area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio

print (f"El area es: {area}")
print (f"El preimetro es {perimetro}")

#Ejercicio 5
segundos = float(input("Ingrese los segundos"))
horas = segundos / 3600
print (f"Las horas correspondientes serian: {horas}")

#Ejercicio 6
numero = int(input("Ingrese un número: "))

print(f"{numero} x 1 = {numero*1}")
print(f"{numero} x 2 = {numero*2}")
print(f"{numero} x 3 = {numero*3}")
print(f"{numero} x 4 = {numero*4}")
print(f"{numero} x 5 = {numero*5}")
print(f"{numero} x 6 = {numero*6}")
print(f"{numero} x 7 = {numero*7}")
print(f"{numero} x 8 = {numero*8}")
print(f"{numero} x 9 = {numero*9}")
print(f"{numero} x 10 = {numero*10}")

#Ejercicio 7

Numero1 = int(input("Ingrese el primer numero entero"))
Numero2 = int(input("Ingrese el segundo numero entero"))
suma = Numero1 + Numero2
resta = Numero1 - Numero2
multiplicacion = Numero1 * Numero2
division = Numero1 / Numero2
print (f"suma: {suma}, resta: {resta}, multiplicacion: {multiplicacion}, division: {division}")

#Ejercicio 8 
Altura = float(input("Ingrese su altura"))
Peso = float(input("Ingrese su peso"))

Masacorporal = Peso / Altura**2
print(f"Su masa corporal es{Masacorporal}")

#Ejercicio 9
gradoscelcius = float(input("Ingrese los grados celcius"))

Fahrenheit = (celsius * 9/5) + 32

print (f"La temperatura farhrenheit es: {Fahrenheit}")

#Ejercicio10 
num1 = float(input("Ingrese el primer numero"))
num2 = float(input("Ingrese el segundo numero"))
num3 = float(input("Ingrese el tercer numero"))

promedio = (num1 + num2 + num3 )/ 3

print (f"El promedio es {promedio}")