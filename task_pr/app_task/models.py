from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator, MinValueValidator

class UserWithPhone(AbstractUser):
    phone = models.CharField(
        "Номер телефона",
        max_length=17,
        validators=[
            RegexValidator(r"^8 \(9\d{2}\) \d{3}-\d{2}-\d{2}$")
        ]
    )

User = get_user_model()

class Course(models.Model):
    name = models.CharField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='courses/', blank=True, null=True)
    duration = models.CharField(max_length=50, default='Не указана')
    def __str__(self):
        return self.name
    

class Application(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Курс")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"{self.user.username} - {self.service.name}"
    