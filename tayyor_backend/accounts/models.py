from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser


# ======== КАСТОМНЫЙ ПОЛЬЗОВАТЕЛЬ ========
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('client', 'Client'),
        ('freelancer', 'Freelancer'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='client')
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"


# ======== ПРОФИЛЬ ========
def user_resume_upload_path(instance, filename):
    return f'resumes/user_{instance.user.id}/{filename}'


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,  # <— теперь связано с CustomUser
        on_delete=models.CASCADE,
        related_name='profile'
    )
    role = models.CharField(max_length=20, choices=CustomUser.ROLE_CHOICES, default='freelancer')
    phone = models.CharField(max_length=30, blank=True)
    bio = models.TextField(blank=True)
    skills = models.CharField(
        max_length=512,
        blank=True,
        help_text="Comma-separated skills, e.g. Python, Django, React"
    )
    resume = models.FileField(upload_to=user_resume_upload_path, blank=True, null=True)

    def skills_list(self):
        if not self.skills:
            return []
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def __str__(self):
        return f'Profile: {self.user.username}'


# ======== ОПЫТ ========
class Experience(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='experiences')
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200, blank=True)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-start_year']

    def __str__(self):
        return f'{self.title} @ {self.company}'


# ======== ОБРАЗОВАНИЕ ========
class Education(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='education')
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200, blank=True)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-start_year']

    def __str__(self):
        return f'{self.degree} — {self.institution}'
    
# EDUCATION BLOCK FOR PROFILE

class Education(models.Model):
    profile = models.ForeignKey('Profile', related_name='educations', on_delete=models.CASCADE)
    institution = models.CharField(max_length=200)  # Университет или школа
    degree = models.CharField(max_length=200, blank=True, null=True)  # Степень, например "Bachelor's"
    field = models.CharField(max_length=200, blank=True, null=True)  # Специальность
    start_year = models.CharField(max_length=20, blank=True, null=True)
    end_year = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.institution} ({self.degree or ''})"