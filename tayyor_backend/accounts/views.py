from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from .forms import EducationForm
from .models import Education

from .models import Profile  # импорт профиля

User = get_user_model()


# ---------------- Главная страница ----------------
def main_page_view(request):
    return render(request, 'accounts/main_page.html')


# ---------------- Вход ----------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('main_page')
        else:
            return render(request, 'accounts/login.html', {'error': 'Неверные данные'})
    return render(request, 'accounts/login.html')


# ---------------- Регистрация ----------------
def register_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone = request.POST.get('phone')
        role = request.POST.get('role')

        # Проверка совпадения паролей
        if password != confirm_password:
            return render(request, 'accounts/registration.html', {'error': 'Passwords do not match'})

        # Проверка, существует ли пользователь
        if User.objects.filter(username=email).exists():
            return render(request, 'accounts/registration.html', {'error': 'User already exists'})

        # Создание пользователя
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=fullname,
        )

        # Создание профиля, связанного с пользователем
        Profile.objects.create(user=user, phone=phone, role=role)

        # Авторизация после регистрации
        login(request, user)
        return redirect('main_page')

    return render(request, 'accounts/registration.html')


# ---------------- Профиль ----------------
@login_required
def profile_view(request):
    # Получаем или создаём профиль пользователя
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # Обновление данных профиля
        profile.bio = request.POST.get('bio', '').strip()
        profile.phone = request.POST.get('phone', '').strip()
        profile.skills = request.POST.get('skills', '').strip()

        # Загрузка файла резюме
        if 'resume' in request.FILES:
            profile.resume = request.FILES['resume']

        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')

    return render(request, 'accounts/profile.html', {'profile': profile})


from .models import Experience

from .models import Experience, Education

@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # === Обновляем базовую информацию ===
        profile.bio = request.POST.get('bio', '')
        profile.skills = request.POST.get('skills', '')
        profile.phone = request.POST.get('phone', '')
        if request.FILES.get('resume'):
            profile.resume = request.FILES['resume']
        profile.save()

        # === Обновляем опыт работы ===
        profile.experiences.all().delete()

        titles = request.POST.getlist('title')
        companies = request.POST.getlist('company')
        start_years = request.POST.getlist('start_year')
        end_years = request.POST.getlist('end_year')
        descriptions = request.POST.getlist('description')

        for i in range(len(titles)):
            if titles[i].strip():
                Experience.objects.create(
                    profile=profile,
                    title=titles[i].strip(),
                    company=companies[i].strip() if i < len(companies) else '',
                    start_year=start_years[i].strip() if i < len(start_years) else '',
                    end_year=end_years[i].strip() if i < len(end_years) else '',
                    description=descriptions[i].strip() if i < len(descriptions) else '',
                )

        # === Обновляем образование ===
        profile.educations.all().delete()

        institutions = request.POST.getlist('education_institution[]')
        degrees = request.POST.getlist('education_degree[]')
        fields = request.POST.getlist('education_field[]')
        edu_start_years = request.POST.getlist('education_start_year[]')
        edu_end_years = request.POST.getlist('education_end_year[]')

        for i in range(len(institutions)):
            if institutions[i].strip():
                Education.objects.create(
                    profile=profile,
                    institution=institutions[i].strip(),
                    degree=degrees[i].strip() if i < len(degrees) else '',
                    field=fields[i].strip() if i < len(fields) else '',
                    start_year=edu_start_years[i].strip() if i < len(edu_start_years) else '',
                    end_year=edu_end_years[i].strip() if i < len(edu_end_years) else '',
                )

        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')

    return render(request, 'accounts/edit_profile.html', {'profile': profile})


# ---------------- Выход ----------------
def logout_view(request):
    logout(request)
    return redirect('main_page')


# ---------------- Страница цен ----------------
def pricing_view(request):
    return render(request, 'accounts/pricing.html')