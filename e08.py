import json

equipos = [
    {"Nombre": "Real Madrid", "país": "España", "nivelAtaque": 92, "nivelDefensa": 88},
    {"Nombre": "Manchester City", "país": "Inglaterra", "nivelAtaque": 94, "nivelDefensa": 90},
    {"Nombre": "Bayern Munich", "país": "Alemania", "nivelAtaque": 89, "nivelDefensa": 85},
    {"Nombre": "PSG", "país": "Francia", "nivelAtaque": 91, "nivelDefensa": 84}
]

json_datos = json.dumps(equipos, indent=4, ensure_ascii=False)

print("Lista de Equipos en formato JSON:")
print(json_datos)