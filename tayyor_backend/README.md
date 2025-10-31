# 🧩 Tayyor — Freelance Marketplace Platform

**Tayyor** — это веб-платформа для фрилансеров и заказчиков, созданная на **Django**.  
Пользователи могут регистрироваться, создавать профили, добавлять опыт работы, образование и навыки.  
Проект задуман как основа для полноценного маркетплейса услуг в Узбекистане.

---

## 📁 Структура проекта
tayyor_backend/
│
├── accounts/                   # Приложение, отвечающее за пользователей
│   ├── admin.py                # Настройка отображения моделей в Django admin
│   ├── apps.py                 # Конфигурация приложения
│   ├── forms.py                # Django-формы для регистрации и редактирования профиля
│   ├── migrations/             # Автоматически созданные миграции базы данных
│   ├── models.py               # Модели (User, Profile, Experience, Education)
│   ├── templates/              # HTML-шаблоны для страниц
│   │   ├── accounts/           # Основные страницы (login, registration, profile и т.д.)
│   │   └── includes/           # Повторно используемые части шаблонов (header и др.)
│   ├── tests.py                # Тесты (пока пустые)
│   ├── urls.py                 # Маршруты приложения accounts
│   └── views.py                # Логика отображения страниц (View функции и классы)
│
├── static/                     # Статические файлы (CSS, изображения)
│   ├── css/                    # Стили страниц
│   └── images/                 # Изображения и логотипы
│
├── tayyor_backend/             # Главный конфигурационный модуль проекта
│   ├── settings.py             # Основные настройки Django
│   ├── urls.py                 # Глобальные маршруты проекта
│   ├── asgi.py / wsgi.py       # Точки входа сервера
│   └── init.py
│
├── db.sqlite3                  # База данных SQLite
├── manage.py                   # Главный управляющий скрипт Django
└── README.md                   # Документация проекта (этот файл)

---

## ⚙️ Основной функционал

### 🔐 Регистрация и авторизация
- Пользователь создаёт аккаунт с email, паролем и телефоном.  
- После регистрации автоматически создаётся **профиль**.  
- Авторизация осуществляется через стандартные Django-механизмы.

### 👤 Профиль пользователя
Профиль включает:
- Полное имя  
- Email и телефон  
- Роль (например, “Freelancer” или “Customer”)  
- Биографию (About)  
- Навыки (Skills)  
- Опыт работы (Experience)
- Образование (Education)
- Возможность загрузить и скачать **резюме (PDF)**

Страница профиля оформлена в современном дизайне и разбита на блоки:  
**About**, **Skills**, **Experience**, **Education**.

### ✏️ Редактирование профиля
На странице редактирования пользователь может:
- Обновить личную информацию  
- Добавить / изменить навыки  
- Добавить опыт работы (должность, компания, годы, описание)
- Добавить образование (учебное заведение, степень, направление, годы)
- Загрузить PDF-резюме

---

## 🧩 Модели

Основные модели проекта (из `accounts/models.py`):

```python
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)

class Profile(models.Model):
    ROLE_CHOICES = [
        ('freelancer', 'Freelancer'),
        ('customer', 'Customer'),
    ]
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='freelancer')
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, blank=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)

    @property
    def skills_list(self):
        return [s.strip() for s in self.skills.split(',')] if self.skills else []

class Experience(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='experiences')
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100, blank=True)
    start_year = models.IntegerField(blank=True, null=True)
    end_year = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True)

class Education(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=255)
    degree = models.CharField(max_length=255, blank=True)
    field = models.CharField(max_length=255, blank=True)
    start_year = models.IntegerField(blank=True, null=True)
    end_year = models.IntegerField(blank=True, null=True)




🧱 **Структура фронтенда:**
- 📁 Все шаблоны расположены в `accounts/templates/accounts/`
- 🎨 Стили находятся в `static/css/`
- 🖼️ Изображения — в `static/images/`

🧩 **Основные страницы интерфейса:**
| Файл | Назначение |
|------|-------------|
| `login.html` | 🔑 Страница входа |
| `registration.html` | 📝 Регистрация нового пользователя |
| `main_page.html` | 🏠 Главная страница платформы |
| `profile.html` | 👤 Просмотр профиля |
| `edit_profile.html` | ✏️ Редактирование профиля |
| `pricing.html` | 💰 Страница тарифов и подписок |

🧭 **Включаемые компоненты:**
- `accounts/templates/includes/header.html` — 🌐 общая шапка сайта, содержащая логотип Tayyor и навигационное меню.

🪄 **Особенности интерфейса:**
- Современный минималистичный дизайн.  
- Единый тёмно-синий фирменный стиль Tayyor.  
- Разделение шаблонов по функциональности.  
- Поддержка адаптивной верстки и модульной структуры CSS.


# 1️⃣ Клонирование репозитория
git clone https://github.com/username/tayyor.git
cd tayyor

# 2️⃣ Создание и активация виртуального окружения
python3 -m venv venv
source venv/bin/activate    # macOS / Linux
# venv\Scripts\activate      # Windows

# 3️⃣ Установка зависимостей
pip install -r requirements.txt

# 4️⃣ Применение миграций
python manage.py makemigrations
python manage.py migrate

# 5️⃣ Создание суперпользователя (для доступа в админ-панель)
python manage.py createsuperuser

# 6️⃣ Запуск сервера разработки
python manage.py runserver

🌐 Доступ к приложению

После запуска сервер будет доступен по адресу:
🔹 Главная страница: http://127.0.0.1:8000/
🔹 Админ-панель: http://127.0.0.1:8000/admin/

🧱 Требования
	•	Python 3.10+
	•	Django 5.x
	•	SQLite (по умолчанию)
	•	Виртуальное окружение venv
