
#error
#try y el except
try:
    numero = int(input("ingrese un numero:"))
    #lista = [1,2,3,4,5,6,7,8]
    #print(lista[8])
    print(numero)
#except:
    #print("no es un numero valido, por favor solo numeros")
except SyntaxError:
    print("error de sintaxis")
except ValueError:
    print("error: solo numeros, no letras")
except ZeroDivisionError: #numero divisible ´por cero da error
    print("no se puede dividir por cero")



try:
    a = int(input("ingrese un numero:"))
    b = int(input("ingrese un numero:"))
    resultado = a / b
    print(resultado)

except SyntaxError:
    print("error de sintaxis")
except ValueError:
    print("error: solo numeros, no letras")
except ZeroDivisionError: #numero divisible por cero da error
    print("no se puede dividir por cero")

