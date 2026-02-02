from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # Standard fields inherited from AbstractUser:
    # first_name, last_name, username, password, email, is_staff, is_active, date_joined
    
    mobile_number = models.CharField(max_length=15, blank=True, null=True)
    country_code = models.CharField(max_length=5, default='+91')
    pin_code = models.CharField(max_length=10, blank=True, null=True)
    
    # Auto-generated User ID (unique code)
    user_code = models.CharField(max_length=20, unique=True, editable=False)
    
    # Auto-increment Serial Number is handled by the default 'id' field (BigAutoField)

    def save(self, *args, **kwargs):
        if not self.user_code:
            # Generate a unique user code if not present
            # We can use a prefix + next ID, or a random string, or UUID.
            # Here we will use 'USR-' + a random or sequential number.
            # Since 'id' is not available before save for new objects, we might need a signal or 
            # save twice, or use a separate counter.
            # Simple approach: 'USR-' + random 8 hex chars unique.
            import uuid
            self.user_code = f"USR-{uuid.uuid4().hex[:8].upper()}"
            
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username
