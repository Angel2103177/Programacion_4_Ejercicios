# Programa 4: Calcular indice de masa corporal (IMC)

print(" INGRESAR PESO Y ALTURA ")
peso = float(input("Peso (kg): "))
altura = float(input("Altura(m): "))

imc = peso /(altura ** 2)
print("Su IMC es:", imc)