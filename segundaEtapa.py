"""
Archivo principal del proyecto etapa 2
Uso de POO
"""
import re

"""
=========================
Clase Persona
=========================
"""
class Persona():
    def __init__(self):
        self.__id = ""
        self.__nombre = ""

    def capturarId(self):
        while True:
                id_usuario = input("Número de nómina: ")
                if not validar_soloLetrasYNumeros(id_usuario):
                    mostrarMensajesValidación("Nómina en formato incorrecto. Debe capturar solo números y letras.")
                else: 
                    self.__id = id_usuario
                    break

    def capturarNombre(self):
        while True:
            nombre_usuario = input("Nombre de usuario: ")
            if not validar_soloLetrasYEspacios(nombre_usuario):
                mostrarMensajesValidación("Nombre de usuario en formato incorrecto. Debe capturar solo letras.")
            else:
                self.__nombre = nombre_usuario
                break

    def imprimirId(self):
        return self.__id
    
    def imprimirNombre(self):
        return self.__nombre

"""
=========================
Clase videos
=========================
"""
class Video():
    def __init__(self):
        self.__titulo = ""
        self.__nombre = ""
        self.__extension = ""
        self.__tamanio = 0

    def capturarTitulo(self):
        while True:
                    titulo_video = input("Títlo del video: ").strip()
                    if not validar_soloLetrasNumerosYEspacios(titulo_video):
                        mostrarMensajesValidación("Título del video en formato incorrecto. Debe capturar solo números, letras y espacios.")
                    else:
                        self.__titulo = titulo_video
                        break

    def capturarNombre(self):
        while True:            
            nombre_video = input("Nombre del video: ").strip()
            if not validar_soloLetrasNumerosYEspacios(nombre_video):
                mostrarMensajesValidación("Nombre del video en formato incorrecto. Debe capturar solo números, letras y espacios.")
            else:
                self.__nombre = nombre_video
                break               

    def capturarExtension(self):
        while True:
                    extension_video = input("Extensión del video (.mpg, .mov, etc): ").strip()
                    if not validar_soloLetrasYNumeros(extension_video):
                        mostrarMensajesValidación("Extensión del video en formato incorrecto. Debe capturar solo números y letras.")
                    else:
                        self.__extension = extension_video
                        break

    def capturarTamanio(self):
        while True:
            try:
                tamanio_video = input("Tamaño (En MB, máximo 3 MB): ")
                if not validar_decimales(tamanio_video):
                    raise ValueError()
                        
                tamanio_video = float(tamanio_video)

                if not validar_MB(tamanio_video):
                    raise ValueError("fuera_de_rango")

                self.__tamanio = tamanio_video   
                break
            except ValueError as ex:
                if str(ex) == "fuera_de_rango":
                    mostrarMensajesValidación("El archivo no debe pesar más de 3 MB ni menos de 0 MB")
                else:
                    mostrarMensajesValidación("Tamaño del video en formato incorrecto. Debe capturar solo números")

    def imprimirTitulo(self):
        return self.__titulo
    
    def imprimirNombre(self):
        return self.__nombre

    def imprimirExtension(self):
        return self.__extension

    def imprimirTamanio(self):
        return self.__tamanio

"""
=========================
Funciones de validación
=========================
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
=========================
Función para generar archivo de salida
=========================
"""
def crearArchivoVideos(persona, videos):
    try:
        with open("salida.txt", "a", encoding="utf-8") as file:
            linea = "{} | {} | {}".format(persona.imprimirId(), persona.imprimirNombre(), len(videos))
            for video in videos:
                linea += " | {} | {} | {} | {}".format(
                    video.imprimirTitulo(), video.imprimirNombre(), video.imprimirExtension(), video.imprimirTamanio())
            file.write("{}\n".format(linea))
            print("Datos guardados en salida.txt")
    except Exception as ex:
        mostrarMensajesValidación("Error: {}".format(ex))

"""
=========================
Función para capturar usuario
=========================
"""
def capturarUsuario():
    try:
        print("*****************************************************************************")
        print("Plataforma Pro Gol - Watch")
        print("*****************************************************************************")
        usuario = Persona()
        usuario.capturarId()
        usuario.capturarNombre()
        
        while True:
            numVideos = input("Cantidad de videos por subir: ")
            if not validar_soloNumeros(numVideos):
                mostrarMensajesValidación("Cantidad de videos en formato incorrecto. Debe capturar solo números.")
            elif not int(numVideos) > 0:
                mostrarMensajesValidación("debe ingresar un número válido.")
            else:
                break
        salir = confirmarDatos(usuario, int(numVideos))
        return salir
    except Exception as ex:
        print("Error: {}".format(ex))

"""
=========================
Función para confirmar datos y registrar videos
=========================
"""
def confirmarDatos(persona, numVideos):
    while True:
        print("-----------------------------------------------------------------------------")
        respuesta = input("Bienvenido {}, tu número de nómina es {} y estás intentando subir {} videos.\n¿Es correcta la información? Sí/No: "
                          .format(persona.imprimirNombre(), persona.imprimirId(), numVideos)).strip().capitalize()
        if respuesta == "Sí":
            videos = []
            for i in range(numVideos):
                print("-----------------------------------------------------------------------------")
                print("Video {}: \n".format(i + 1))
                video = Video()
                video.capturarTitulo()
                video.capturarNombre()
                video.capturarExtension()
                video.capturarTamanio()

                videos.append(video)
            crearArchivoVideos(persona, videos)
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

"""Función principal"""
if __name__ == '__main__':
     while True:
        salir = capturarUsuario()
        if salir:
            break
