from sensores import leer_temperatura, leer_presion
import time
from datetime import datetime
import os
import csv

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Guardando datos en:", os.getcwd())
archivo = open("datos.csv", mode="a",newline="")
writer = csv.writer(archivo)
writer.writerow(["Fecha","Temperatura (C)", "presión(bar)"])

print("sistema de monitoreo industrial iniciado")

while True:
    temperatura = leer_temperatura()
    presion = leer_presion()
    fecha =   datetime.now().strftime("%Y-%m-%d %H:%M: %S")

    print(f"[{fecha}] Temp: {temperatura} °C | presión: {presion}bar") 
    writer.writerow([fecha, temperatura, presion])
    time.sleep(5)

    git init 