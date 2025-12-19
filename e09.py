import time
import random
import threading
import asyncio
import multiprocessing

def consulta_db(id):
    tiempo = random.randint(1, 5)
    print(f"  > Consulta {id} iniciando (espera: {tiempo}s)...")
    time.sleep(tiempo)
    return f"Resultado {id}"

def ejecutar_hilos():
    print("\nEjecutando con Hilos (Threading):")
    inicio = time.perf_counter()
    hilos = []
    for i in range(3):
        h = threading.Thread(target=consulta_db, args=(i+1,))
        hilos.append(h)
        h.start()
    for h in hilos:
        h.join()
    print(f"Tiempo total Hilos: {time.perf_counter() - inicio:.2f}s")

def ejecutar_procesos():
    print("\nEjecutando con Procesos (Multiprocessing):")
    inicio = time.perf_counter()
    procesos = []
    for i in range(3):
        p = multiprocessing.Process(target=consulta_db, args=(i+1,))
        procesos.append(p)
        p.start()
    for p in procesos:
        p.join()
    print(f"Tiempo total Procesos: {time.perf_counter() - inicio:.2f}s")

async def consulta_async(id):
    tiempo = random.randint(1, 5)
    print(f"  > Consulta {id} asíncrona iniciando (espera: {tiempo}s)...")
    await asyncio.sleep(tiempo)

async def ejecutar_async():
    print("\nEjecutando con Tareas Asíncronas (Asyncio):")
    inicio = time.perf_counter()
    await asyncio.gather(consulta_async(1), consulta_async(2), consulta_async(3))
    print(f"Tiempo total Asyncio: {time.perf_counter() - inicio:.2f}s")

if __name__ == "__main__":
    ejecutar_hilos()
    ejecutar_procesos()
    asyncio.run(ejecutar_async())