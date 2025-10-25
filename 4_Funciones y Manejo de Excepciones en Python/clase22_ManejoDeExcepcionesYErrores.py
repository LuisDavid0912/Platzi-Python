# res = "10" + 5 #type error

try:
    divisor = int(input("Ingresa un numerk divisorio: "))
    result = 100 / divisor
    print("El resultado es:", result)
except ZeroDivisionError as e:
    print("Error: El divisor no puede ser cero")
    print("Ha ocurrido un error, ", e)
except ValueError as e:
    print("Error: Debes ingresar un número válido", e)

# En ciertas ocasiones necesitarás errores personalizados para tu programa. Para levantar una excepción o error puedes utilizar raise y seguido de la clase del error con un mensaje personalizado.

# Por ejemplo, creemos una función que evalúe la edad de un usuario no sea negativa y que no sea menor de edad.

# def verificar_edad(edad):
#     if edad < 0:
#         raise ValueError("La edad no puede ser negativa")
#     elif edad < 18:
#         raise Exception("La persona es menor de edad")
#     else:
#         return "Edad válida"