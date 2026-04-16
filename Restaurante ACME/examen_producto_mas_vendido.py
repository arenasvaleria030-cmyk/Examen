#El gerente desea conocer qué producto es el más vendido en un rango de fechas.

#El comando debe:

#Solicitar fecha inicial y final
#Procesar facturas y contar productos vendidos.
#Imprimir en pantalla el producto más vendido (código, nombre y cantidad).
#Guardar resultado en archivo JSON dentro de /reports.
#Requisitos
#Función: producto_mas_vendido(fecha_inicio, fecha_fin)
#Validar existencia de facturas en el rango.
#JSON con resumen y fecha de consulta.
#Entrega
#Módulo/función y ejemplo de archivo en el repo.

import json

from datetime import datetime 
from collections import defaultdict
from pathlib import Path

def ranking_producto_mas_vendido(fecha_inicio, fecha_fin):
  
inicio = datetime.strftime(fecha_inicio,"%y-%m-%d"),
fin = datetime.strftime(fecha_fin,"%y-%m-%d")

producto_mas_vendido = defaultdict(int)
ruta_facturas = Path("/data/facturas")

for archivo in ruta_facturas.glob("*json"):
 with open (archivo, "r", encoding="ulf-8")as f:

  factura = json.load(f)

fecha_factura = datetime.strftime(factura["fecha"],"%y-%m-%d")

if inicio <= fecha_factura <= fin:
    for item in factura("productos"):

      nombre = item["nombre"]
      cantidad = item["cantidad"]
      producto_mas_vendido[nombre]+=cantidad

ranking_completo = sorteo(producto_mas_vendido.items(),key=lambda x:x[1])

print("===producto mas vendido===")
print(f"rango:"{fecha_inicio}a{fecha_fin}/n*) 


