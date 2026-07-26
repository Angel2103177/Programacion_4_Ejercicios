# Programa para calcular el area de un rectangulo
print ( " = HALLAR EL AREA DE UN RECTANGULO =  ")
print ("  Area = BASE * ALTURA  ")

BASE = float ( input ( " Ingrese el valor de la base (cm) :") )
ALTURA = float (input ( "Ingrese el valor de la altura (cm) :"))


AREA = round (BASE * ALTURA ,2)
print ( "El area del rectangulo es ", AREA,"cm²")