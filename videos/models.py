from django.db import models

# Create your models here.
class Usuario(models.Model):
    id = models.CharField(max_length=10, primary_key=True)
    nombre = models.CharField(max_length=50)
    password = models.CharField(max_length=20)

    class Meta:
        db_table = 'tbl_usuario'
        managed = False
    
    def __str__(self):
        return self.nombre

class Video(models.Model):
    id_video = models.AutoField(primary_key=True)#
    nombre_video = models.CharField(max_length=50)
    extension_video = models.CharField(max_length=5)
    tamanio_video = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'tbl_video'
        managed = False
    
    def __str__(self):
        return self.nombre_video

class Video_Usuario(models.Model):
    id = models.AutoField(primary_key=True)
    video = models.ForeignKey(Video, db_column='id_video', on_delete=models.CASCADE)
    usuario = models.ForeignKey(Usuario, db_column= 'id_usuario', on_delete=models.CASCADE)

    class Meta:
        db_table = 'tbl_video_usuario'
        managed = False,