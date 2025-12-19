import re
delimitadores = r'[+\-*/]'

ope = input("Ingrese una operaciòn (+, -, *, /). Ejm: 4*8: ")

def calcular(operacion):
    try:
        numeros = re.split(delimitadores, operacion)
        if len(numeros) != 2:
            raise Exception("Operación inválida")

        num1 = float(numeros[0])
        num2 = float(numeros[1])

        if operacion.find('+') != -1:
            return num1+num2
        elif operacion.find('-') != -1:
            return num1-num2
        elif operacion.find('*') != -1:
            return num1*num2
        elif operacion.find('/') != -1:
            if num2 == 0:
                raise Exception("No se puede dividir entre cero")
            else:
                return num1/num2
        else:
            raise Exception("Operador inválido")
        
    except ValueError:
        raise Exception(f"Los operandos '{num1}' y '{num2}' deben ser válidos")

try:
    print(f"Error: {calcular(ope)}")

except Exception as e:
    print(f"Error: {e}")