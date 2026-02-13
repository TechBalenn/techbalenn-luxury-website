from django.contrib.auth.base_user import BaseUserManager



class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, mobile, email, password=None, **extra_fields):
        if not mobile:
            raise ValueError(('The mobile is not set'))

        email = self.normalize_email(email)
        user = self.model(mobile=mobile , email=email, password=password, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, mobile, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(("Superuser must have staff=True"))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(("Superuser must have superuser=True"))
        
        return self.create_user(mobile, email,  password, **extra_fields)