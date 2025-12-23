from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
  
    phone_regex = RegexValidator(
        regex=r'^(\+213|0)(5|6|7)[0-9]{8}$',
        message="Phone number must be in the format: +213XXXXXXXXX or 0XXXXXXXXX"
    )
    phone = models.CharField(
        max_length=15, 
        blank=True, 
        null=True,
        validators=[phone_regex]
    )
    
    address = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    

    def get_profile_picture_url(self):
        if self.profile_picture and hasattr(self.profile_picture, 'url'):
            return self.profile_picture.url
        return None