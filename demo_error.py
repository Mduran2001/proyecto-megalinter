import os 
import sys
import json

def calcular_total(precio, cantidad):
    resultado=precio*cantidad
    print("Resultado:",resultado)
    return resultado

def validar_usuario(nombre,edad):
    if edad>18:
        mensaje="Usuario válido"
    else:
        mensaje="Usuario no válido"
        return mensaje
    
    variable_sin_usar = 100

    calcular_total(10,5)
    validar_usuario("Juan",20)