from django.contrib.auth.forms import UserCreationForm
from .models import UserWithPhone

class UserWithPhoneForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserWithPhone
        fields = ("username", "phone",)