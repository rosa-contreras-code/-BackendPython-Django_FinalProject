"""
Archivo principal del proyecto
"""
import re

"""
Función para capturar usuario
"""
def capturarUsuario():
    try:
        print("*****************************************************************************")
        print("Plataforma Pro Gol - Watch")
        print("*****************************************************************************")
        while True:
            id_usuario = input("Número de nómina: ")
            if not validar_soloLetrasYNumeros(id_usuario):
                mostrarMensajesValidación("Nómina en formato incorrecto. Debe capturar solo números y letras.")
            else: 
                break
        while True:
            nombre_usuario = input("Nombre de usuario: ")
            if not validar_soloLetrasYEspacios(nombre_usuario):
                mostrarMensajesValidación("Nombre de usuario en formato incorrecto. Debe capturar solo letras.")
            else:
                break
        while True:
            numVideos = input("Cantidad de videos por subir: ")
            if not validar_soloNumeros(numVideos):
                mostrarMensajesValidación("Cantidad de videos en formato incorrecto. Debe capturar solo números.")
            else:
                break
        salir = confirmarDatos({"id_usuario": id_usuario, "nombre_usuario": nombre_usuario, "numVideos": int(numVideos)})
        return salir
    except Exception as ex:
        print("Error: {}".format(ex))

"""
Funciones de validación
"""
def validar_soloLetrasYNumeros(valor):
    """Valida el formato para permitir solo alfanumérico"""
    return bool(re.fullmatch("[A-Za-z0-9]+", valor))

def validar_soloLetrasNumerosYEspacios(valor):
    """Valida el formato para permitir solo alfanumérico, espacios y acentos"""
    return bool(re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ0-9 ]+", valor)) and valor.strip() != ""

def validar_soloLetrasYEspacios(valor):
    """Valida que el valor sea solo letras y espacios"""
    return bool(re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", valor)) and valor.strip() != ""

def validar_soloNumeros(valor):
    "Valida que el valor sea un número entero"
    return bool(re.fullmatch("[0-9]+", valor))

def validar_decimales(valor):
    """Valida que el valor sea entero o decimal positivo"""
    return bool(re.fullmatch(r"\d+(\.\d+)?", valor))

def validar_MB(valor):
    "Valida que el tamaño de Mb no sea mayor a 3 ni menor a 0"
    return 0 <= valor <=  3

"""Función para imprimir mensajes de error"""
def mostrarMensajesValidación(mensaje):
    print("------{}".format(mensaje))

"""
Función para confirmar datos y registrar videos
"""
def confirmarDatos(datosUsuario):
    while True:
        print("-----------------------------------------------------------------------------")
        respuesta = input("Bienvenido {}, tu número de nómina es {} y estás intentando subir {} videos.\n¿Es correcta la información? Sí/No: "
                          .format(datosUsuario["nombre_usuario"], datosUsuario["id_usuario"], datosUsuario["numVideos"])).strip().capitalize()
        if respuesta == "Sí":
            videos = []
            for i in range(datosUsuario["numVideos"]):
                print("-----------------------------------------------------------------------------")
                print("Video {}: \n".format(i + 1))
                while True:
                    titulo_video = input("Títlo del video: ").strip()
                    if not validar_soloLetrasNumerosYEspacios(titulo_video):
                        mostrarMensajesValidación("Título del video en formato incorrecto. Debe capturar solo números, letras y espacios.")
                    else:
                        break
                
                while True:            
                    nombre_video = input("Nombre del video: ").strip()
                    if not validar_soloLetrasNumerosYEspacios(nombre_video):
                        mostrarMensajesValidación("Nombre del video en formato incorrecto. Debe capturar solo números, letras y espacios.")
                    else:
                        break
                    
                while True:
                    extension_video = input("Extensión del video (.mpg, .mov, etc): ").strip()
                    if not validar_soloLetrasYNumeros(extension_video):
                        mostrarMensajesValidación("Extensión del video en formato incorrecto. Debe capturar solo números y letras.")
                    else:
                        break

                while True:
                    try:
                        tamanio_video = input("Tamaño (En MB, máximo 3 MB): ")
                        if not validar_decimales(tamanio_video):
                            raise ValueError()
                        
                        tamanio_video = float(tamanio_video)

                        if not validar_MB(tamanio_video):
                            raise ValueError("fuera_de_rango")
                        
                        break
                    except ValueError as ex:
                        if str(ex) == "fuera_de_rango":
                            mostrarMensajesValidación("El archivo no debe pesar más de 3 MB ni menos de 0 MB")
                        else:
                            mostrarMensajesValidación("Tamaño del video en formato incorrecto. Debe capturar solo números")

                video = {
                    "titulo_video" : titulo_video,
                    "nombre_video" : nombre_video,
                    "extension_video" : extension_video,
                    "tamanio_video" : tamanio_video
                }
                
                videos.append(video)
            crearArchivoVideos(datosUsuario, videos)
            return False
        elif(respuesta == "No"):
            while True:
                respuesta = input("¿Deseas salir del sistema? Sí/No: ").strip().capitalize()
                if respuesta == "Sí":
                    print("Muchas gracias por haber usado nuestro sistema. ¡Hasta pronto!.")
                    return True
                elif respuesta == "No":
                    return  False # vuelve al while principal
                else: 
                    mostrarMensajesValidación("Respuesta no válida")
        else:
            mostrarMensajesValidación("Respuesta no válida")

"""Función para generar archivo de salida """
def crearArchivoVideos(datosUsuario, videos):
    try:
        with open("salida.txt", "a", encoding="utf-8") as file:
            linea = "{} | {} | {}".format(datosUsuario["id_usuario"], datosUsuario["nombre_usuario"], datosUsuario["numVideos"])
            for video in videos:
                linea += " | {} | {} | {} | {}".format(video["titulo_video"], video["nombre_video"], video["extension_video"], video["tamanio_video"])
            file.write("{}\n".format(linea))
            print("Datos guardados en salida.txt")
    except Exception as ex:
        mostrarMensajesValidación("Error: {}".format(ex))

"""Función principal"""
if __name__ == '__main__':
     while True:
        salir = capturarUsuario()
        if salir:
            break
