import re

class OperadorInvalidoError(Exception):
    pass

def calcular(operacion):
    delimitadores = r'([+\-*/])'
    
    try:
        componentes = re.split(delimitadores, operacion.replace(" ", ""))

        if len(componentes) != 3:
            raise Exception("Formato inválido. Use: numer - operador - número")

        num1_str, operador, num2_str = componentes

        n1 = float(num1_str)
        n2 = float(num2_str)

        if operador == '+': return n1 + n2
        if operador == '-': return n1 - n2
        if operador == '*': return n1 * n2
        if operador == '/':
            if n2 == 0:
                return "Error: División entre cero"
            return n1 / n2
        
        raise OperadorInvalidoError(f"Operador '{operador}' no soportado")

    except ValueError:
        return "Error: Los valores ingresados no son números válidos."
    except OperadorInvalidoError as e:
        return str(e)
    except Exception as e:
        return f"Error inesperado: {e}"

ope = input("Ingrese operación (ejm: 4*8): ")
resultado = calcular(ope)
print(f"Resultado: {resultado}")