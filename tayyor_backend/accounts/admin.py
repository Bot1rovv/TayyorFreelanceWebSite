from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Profile, Experience, Education


# ========== CUSTOM USER ==========
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'role', 'phone', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email', 'first_name', 'phone')
    ordering = ('username',)
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {'fields': ('role', 'phone')}),
    )


# ========== INLINE-КЛАССЫ ДЛЯ ПРОФИЛЯ ==========
class ExperienceInline(admin.TabularInline):
    model = Experience
    extra = 0


class EducationInline(admin.TabularInline):
    model = Education
    extra = 0


# ========== PROFILE ==========
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone')
    search_fields = ('user__username', 'user__email', 'phone', 'skills')
    list_filter = ('role',)
    inlines = [ExperienceInline, EducationInline]


# ========== EXPERIENCE ==========
@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('profile', 'title', 'company', 'start_year', 'end_year')
    search_fields = ('title', 'company', 'description')
    list_filter = ('start_year', 'end_year')


# ========== EDUCATION ==========
@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('profile', 'institution', 'degree', 'start_year', 'end_year')
    search_fields = ('institution', 'degree', 'description')
    list_filter = ('start_year', 'end_year')