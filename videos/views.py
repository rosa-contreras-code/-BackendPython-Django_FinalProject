from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Usuario, Video, Video_Usuario

import re

# Create your views here.
def inicio(request):
    """
    Función que regresa a la pantalla principal
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')
    
    try:
        usuario = Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        request.session.flush()
        return redirect('login')
    
    return render(request, "inicio.html", {
        "usuario": usuario
    })

def login(request):
    """
    Función de la pantalla de inicio de sesión
    """
    if request.method == "POST":
        try:
            id_usuario = request.POST['id_usuario']
            password = request.POST['password']

            usuario = Usuario.objects.get(id=id_usuario)

            if  password != usuario.password:
                return render(request, "login.html", {
                "error": "Datos inválidos"
                })
            
            """Guardar sesión"""
            request.session['usuario_id'] = usuario.id
            return redirect('inicio')
        except  Usuario.DoesNotExist:
            return render(request, "login.html", {
                "error": "Datos inválidos"
            })
    return render(request, "login.html")

def logout(request):
    """
    Función para cerrar sesión
    """
    request.session.flush()
    return redirect('login')

def mostrar_usuarios(request):
    """
    Muestra el listado de usuarios
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')
    try:
        buscar = request.GET.get('buscar')
        if buscar:
            usuarios = Usuario.objects.filter(
                Q(nombre__icontains=buscar) |
                Q(id__icontains=buscar)
            )
        else:
            usuarios = Usuario.objects.all()
        
        paginator = Paginator(usuarios, 10)  # 10 usuarios por página
        page_number = request.GET.get('page')
        usuarios = paginator.get_page(page_number)
    except Exception:
        return render(request, 'usuarios/usuarios.html', {
            'error': 'Error al obtener los usuarios'
        })
    return render(request,'usuarios/usuarios.html',{'usuarios':usuarios} )


def registrar_usuario(request):
    """
    Función para la vista y el registro de un nuevo usuario
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    if request.method == "POST":

        id_usuario = request.POST['id_usuario']
        nombre = request.POST['nombre']
        password = request.POST['password']

        if not id_usuario:
            return render(request, "usuarios/usuario.html", {"error": "El campo Número de Nómina es obligatorio"})

        if not validar_soloLetrasYNumeros(id_usuario):
            return render(request, "usuarios/usuario.html", {"error": "Nómina en formato incorrecto. Debe capturar solo números y letras."})
        
        if not nombre:
            return render(request, "usuarios/usuario.html", {"error": "El campo nombre es obligatorio"})
        
        if not validar_soloLetrasYEspacios(nombre):
            return render(request, "usuarios/usuario.html", {"error":"Nombre de usuario en formato incorrecto. Debe capturar solo letras."})
        
        if not password:
            return render(request, "usuarios/usuario.html", {"error": "La contraseña es obligatoria"})
        try:
            existUsuario = Usuario.objects.get(id=id_usuario)
            if existUsuario:
                return render(request, "usuarios/usuario.html", {"error": "Ya existe un usuario con ese número de nómina."})
        except Usuario.DoesNotExist:
            pass
        
        try:
            Usuario.objects.create(
                id=id_usuario,
                nombre=nombre,
                password=password
            )
        except Exception:
            return render(request, "usuarios/usuario.html", {
                "error": "Error al registrar el usuario"
            })
        messages.success(request, "Usuario registrado correctamente")
        return redirect('usuarios')

    return render(request, "usuarios/usuario.html")

def editUsuario(request, id):
    """
    Función para la vista y el edición de un usuario
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    try:
        usuario = Usuario.objects.get(id=id)
    except Usuario.DoesNotExist:
        return redirect('usuarios')
    
    if request.method == 'POST':
        try:
            usuario.nombre = request.POST.get('nombre')
            usuario.password = request.POST.get('password')
            
            if not usuario.nombre:
                context = {
                'usuario': usuario,
                'error': "El campo nombre es obligatorio"
                }
                return render(request, 'usuarios/editUsuario.html', context)
            
            if not validar_soloLetrasYEspacios(usuario.nombre):
                context = {
                'usuario': usuario,
                'error': "Nombre de usuario en formato incorrecto. Debe capturar solo letras."
                }
                return render(request, 'usuarios/editUsuario.html', context)
            
            if not usuario.password:
                context = {
                'usuario': usuario,
                'error': "La contraseña es obligatoria."
                }
                return render(request, 'usuarios/editUsuario.html' ,context)

            usuario.save()
        except Exception:
            return render(request,'usuarios/editUsuario.html',{
                'usuario':usuario,
                'error':"Error al actualizar el usuario"
            })
        messages.success(request, "Usuario actualizado correctamente")
        return redirect('usuarios')
    
    context = {
        'usuario': usuario,
        }

    return render(request,'usuarios/editUsuario.html',context)

def deleteUsuario(request, id):
    """
    Función para la vista y la eliminación de un usuario
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    try:
        usuario = Usuario.objects.get(id=id)
    except Usuario.DoesNotExist:
        return redirect('usuarios')

    if request.method == 'POST':
        try:
            usuario.delete()
        except Exception:
            return render(request,'usuarios/usuarios.html',{
                'usuario':usuario,
                'error':"No se pudo eliminar el usuario"
            })
        
        messages.success(request, "Usuario eliminado correctamente")
        return redirect('usuarios')

    context = {
        'usuario': usuario,
    }

    return render(request, 'usuarios/deleteUsuario.html', context)

def confirmar_videos(request):
    """Guarda la cantidad de videos a registrar"""
    if request.method == "POST":

        cantidad = int(request.POST.get("cantidad_videos"))

        # Guardamos en sesión
        request.session["cantidad_videos"] = cantidad

        return redirect("form_videos")

    return redirect("inicio")

def form_videos(request):

    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    cantidad = request.session.get("cantidad_videos")

    if not cantidad:
        return redirect("inicio")

    return render(request, "videos/registrarVideos.html", {
        "cantidad": range(cantidad)
    })

def guardar_videos(request):

    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    cantidad = request.session.get("cantidad_videos")

    try:
        usuario = Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        return redirect('login')

    if request.method == "POST":

        for i in range(cantidad):

            nombre_video = request.POST.get(f"nombre_video_{i}")
            extension_video = request.POST.get(f"extension_video_{i}")
            tamanio_video = request.POST.get(f"tamanio_video_{i}")

            # VALIDACIONES
            if not nombre_video:
                return render(request, "videos/registrarVideos.html", {"error": "Nombre obligatorio", "cantidad": range(cantidad)})

            if not validar_soloLetrasNumerosYEspacios(nombre_video):
                return render(request, "videos/registrarVideos.html", {"error": "Nombre inválido", "cantidad": range(cantidad)})

            if not extension_video:
                return render(request, "videos/registrarVideos.html", {"error": "Extensión obligatoria", "cantidad": range(cantidad)})

            if not validar_soloLetrasYNumeros(extension_video):
                return render(request, "videos/registrarVideos.html", {"error": "Extensión inválida", "cantidad": range(cantidad)})

            if not tamanio_video:
                return render(request, "videos/formregistrarVideos_videos.html", {"error": "Tamaño obligatorio", "cantidad": range(cantidad)})

            if not validar_decimales(tamanio_video):
                return render(request, "videos/registrarVideos.html", {"error": "Tamaño inválido", "cantidad": range(cantidad)})

            tamanio_video = float(tamanio_video)

            if not validar_MB(tamanio_video):
                return render(request, "videos/registrarVideos.html", {"error": "Máx 3 MB", "cantidad": range(cantidad)})

            # GUARDAR
            video = Video.objects.create(
                nombre_video=nombre_video,
                extension_video=extension_video,
                tamanio_video=tamanio_video
            )

            Video_Usuario.objects.create(
                usuario=usuario,
                video=video
            )

        messages.success(request, "Todos los videos se guardaron correctamente")
        return redirect("videos")

    return redirect("inicio")





def subir_video(request):
    """
    Función para la vista y el registro de un nuevo video
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')
    
    if request.method == "POST":

        nombre_video = request.POST['nombre_video']
        extension_video = request.POST['extension_video']
        tamanio_video = request.POST['tamanio_video']

        if not nombre_video:
            return render(request, "videos/video.html", {"error": "El campo Nombre del Video es obligatorio"})

        if not validar_soloLetrasNumerosYEspacios(nombre_video):
            return render(request, "videos/video.html", {"error":"Nombre del video en formato incorrecto. Debe capturar solo números, letras y espacios."})

        if not extension_video:
            return render(request, "videos/video.html", {"error": "El campo Extensión del Video es obligatorio"})
        
        if not validar_soloLetrasYNumeros(extension_video):
            return render(request, "videos/video.html", {"error":"Extensión del video en formato incorrecto. Debe capturar solo números y letras."})
        
        if not tamanio_video:
            return render(request, "videos/video.html", {"error": "El campo Tamaño del Video es obligatorio"})
        
        if not validar_decimales(tamanio_video):
            return render(request, "videos/video.html", {"error":"Tamaño del video en formato incorrecto. Debe capturar solo números."})
                        
        tamanio_video = float(tamanio_video)

        if not validar_MB(tamanio_video):
           return render(request, "videos/video.html", {"error":"El archivo no debe pesar más de 3 MB ni menos de 0 MB"})

        try:
            video = Video.objects.create(
                nombre_video=nombre_video,
                extension_video=extension_video,
                tamanio_video=tamanio_video
            )
        except Exception:
            return render(request,"videos/video.html",{
                "error":"Error al guardar el video"
            })

        try:
            usuario = Usuario.objects.get(id=usuario_id)
        except Usuario.DoesNotExist:
            return render(request,"videos/video.html",{
                "error":"El usuario no existe"
            })

        Video_Usuario.objects.create(
            usuario=usuario,
            video=video
        )
        messages.success(request, "Video subido correctamente")
        return redirect('videos')

    return render(request, "videos/video.html")

# def mostrar_videos(request):
#     """
#     Muestra el listado de videos
#     """
#     #Validación de sesión
#     usuario_id = request.session.get('usuario_id')
#     if not usuario_id:
#         return redirect('login')
#     try:
#         buscar = request.GET.get('buscar')
#         if buscar:
#             videos = Video.objects.filter(
#                 Q(nombre_video__icontains=buscar) |
#                 Q(extension_video__icontains=buscar) |
#                 Q(tamanio_video__icontains=buscar)
#             )
#         else:
#             videos = Video.objects.all()
        
#         paginator = Paginator(videos, 10)  # 10 videos por página
#         page_number = request.GET.get('page')
#         videos = paginator.get_page(page_number)
#     except Exception:
#         return render(request, 'videos/videos.html', {
#             'error': 'Error al obtener los videos'
#         })
#     return render(request,'videos/videos.html',{'videos':videos} )
def mostrar_videos(request):
    """
    Muestra el listado de videos
    """
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    try:
        buscar = request.GET.get('buscar')

        if buscar:
            videos = Video_Usuario.objects.select_related('video', 'usuario').filter(
                Q(video__nombre_video__icontains=buscar) |
                Q(video__extension_video__icontains=buscar) |
                Q(video__tamanio_video__icontains=buscar) |
                Q(usuario__nombre__icontains=buscar)
            )
        else:
            videos = Video_Usuario.objects.select_related('video', 'usuario').all()

        paginator = Paginator(videos, 10)
        page_number = request.GET.get('page')
        videos = paginator.get_page(page_number)

    except Exception:
        return render(request, 'videos/videos.html', {
            'error': 'Error al obtener los videos'
        })

    return render(request, 'videos/videos.html', {
        'videos': videos
    })

def editVideo(request, id):
    """
    Función para la vista y el edición de un video
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    try:
        video = Video.objects.get(id_video=id)
    except Video.DoesNotExist:
        return redirect('videos')
    
    if request.method == 'POST':
        try:
            video.nombre_video = request.POST.get('nombre_video')
            video.extension_video = request.POST.get('extension_video')
            video.tamanio_video = request.POST.get('tamanio_video')

            if not video.nombre_video:
                context = {
                'video': video,
                'error': "El campo Nombre del Video es obligatorio"
                }
                return render(request, 'videos/editVideo.html', context)

            if not validar_soloLetrasNumerosYEspacios(video.nombre_video):
                context = {
                'video': video,
                'error': "Nombre del video en formato incorrecto. Debe capturar solo números, letras y espacios."
                }
                return render(request, 'videos/editVideo.html', context)

            if not video.extension_video:
                context = {
                'video': video,
                'error': "El campo Extensión del Video es obligatorio."
                }
                return render(request, 'videos/editVideo.html', context)
            
            if not validar_soloLetrasYNumeros(video.extension_video):
                context = {
                'video': video,
                'error': "Extensión del video en formato incorrecto. Debe capturar solo números y letras."
                }
                return render(request, 'videos/editVideo.html', context)
            
            if not video.tamanio_video:
                context = {
                'video': video,
                'error': "El campo Tamaño del Video es obligatorio."
                }
                return render(request, 'videos/editVideo.html', context)
            
            if not validar_decimales(video.tamanio_video):
                context = {
                'video': video,
                'error': "El archivo no debe pesar más de 3 MB ni menos de 0 MB."
                }
                return render(request, 'videos/editVideo.html', context)
                            
            video.tamanio_video = float(video.tamanio_video)

            if not validar_MB(video.tamanio_video):
                context = {
                'video': video,
                'error': "El archivo no debe pesar más de 3 MB ni menos de 0 MB."
                }
                return render(request, 'videos/editVideo.html', context)
            
            video.save()
        except Exception:
            return render(request,'videos/editVideo.html',{
                'video':video,
                'error':"Error al actualizar el video"
            })
        messages.success(request, "Video actualizado correctamente")
        return redirect('videos')
    
    context = {
        'video': video,
        }
    return render(request,'videos/editVideo.html',context)

def deleteVideo(request, id):
    """
    Función para la vista y la eliminación de un video
    """
    #Validación de sesión
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')

    try:
        video = Video.objects.get(id_video=id)
    except Video.DoesNotExist:
        return redirect('videos')

    if request.method == 'POST':
        try:
            video.delete()
        except Exception:
            return render(request,'videos/videos.html',{
                'video':video,
                'error':"No se pudo eliminar el video"
            })
        
        messages.success(request, "Video eliminado correctamente")
        return redirect('videos')

    context = {
        'video': video,
    }

    return render(request, 'videos/deleteVideo.html', context)

# def clientes_list(request):
#     clientes = Clientes.objects.all().order_by('cliente_id')
#     return render(request, 'list.html', {'clientes':clientes})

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



#documentar avance 4
#archivo para instalar lo necesario en env