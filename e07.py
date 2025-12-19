def copiar_archivo_texto(origen, destino):
    try:
        with open(origen, 'r') as f_ori:
            contenido = f_ori.read()
        with open(destino, 'w') as f_des:
            f_des.write(contenido)

    except FileNotFoundError:
        print("Error: Archivo no encontrado")

    except Exception as e:
        print("Ocurrió un error")

copiar_archivo_texto("datos.txt", "llegada.txt")

def copiar_archivo_binario(origen, destino):
    try:
        tamano_bloque = 4096 
        
        with open(origen, 'rb') as f_origen:
            with open(destino, 'wb') as f_destino:
                while True:
                    bloque = f_origen.read(tamano_bloque)
                    if not bloque:
                        break
                    f_destino.write(bloque)
                    
    except FileNotFoundError:
        print("Error: No se encontró el archivo binario de origen.")
    except Exception as e:
        print(f"Error: {e}")

copiar_archivo_binario('imagen.png', 'imagen_copia.png')