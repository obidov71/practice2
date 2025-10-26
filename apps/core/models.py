from django.db import models

# Create your models here.

class Student(models.Model):
    surname = models.TextField(verbose_name="Фамилия")
    name = models.TextField(verbose_name="Имя")
    age = models.CharField(max_length=3,verbose_name="Возраст")
    email = models.EmailField(verbose_name="Электронная почта")
    locate = models.TextField(verbose_name="Адрес")
    description = models.TextField(verbose_name="Описание")

    def __str__(self):
        return self.surname

    class Meta:
        verbose_name="Информация сайта"
        verbose_name_plural="Информация сайта"