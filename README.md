# EduFlow

EduFlow یک پروژه آموزشی مبتنی بر Django است که برای مدیریت کاربران، دوره‌ها، درس‌ها و ثبت‌نام دانشجویان در دوره‌ها توسعه داده می‌شود.

## امکانات فعلی

- مدل کاربر سفارشی بر پایه `AbstractUser`
- پشتیبانی از نقش‌های مدرس و دانشجو
- ذخیره شماره تلفن کاربر
- مدیریت دوره‌ها، درس‌ها و ثبت‌نام‌ها
- پنل مدیریت Django
- پایگاه داده SQLite برای اجرای محلی

## پیش‌نیازها

قبل از شروع، موارد زیر را نصب کنید:

- Python 3.10 یا نسخه جدیدتر
- Git
- دسترسی به ترمینال یا PowerShell

## نصب و اجرای پروژه

### ۱. Clone کردن پروژه

ابتدا پروژه را از مخزن Git دریافت کنید. مقدار `<repository-url>` را با آدرس واقعی مخزن جایگزین کنید:

```bash
git clone <repository-url>
cd EduFlow
```

اگر نام پوشه پروژه بعد از clone متفاوت بود، با دستور `cd` وارد همان پوشه‌ای شوید که فایل `README.md` در آن قرار دارد.

### ۲. ساخت محیط مجازی

ساخت محیط مجازی باعث می‌شود پکیج‌های این پروژه از پکیج‌های سایر پروژه‌های Python جدا باشند.

#### Windows PowerShell

```powershell
python -m venv .venv
```

#### macOS و Linux

```bash
python3 -m venv .venv
```

### ۳. فعال کردن محیط مجازی

#### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

پس از فعال شدن، معمولاً عبارت `(.venv)` در ابتدای خط ترمینال نمایش داده می‌شود. اگر PowerShell اجازه اجرای اسکریپت فعال‌سازی را نداد، این دستور را فقط برای کاربر فعلی اجرا کنید:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Windows Command Prompt

```bat
.venv\Scripts\activate.bat
```

#### macOS و Linux

```bash
source .venv/bin/activate
```

### ۴. نصب Django

در حالی که محیط مجازی فعال است، Django را نصب کنید:

```bash
pip install django
```

برای بررسی نصب می‌توانید نسخه Django را ببینید:

```bash
python -m django --version
```

### ۵. ورود به پوشه پروژه Django

فایل `manage.py` داخل پوشه `eduflow` قرار دارد. از ریشه مخزن وارد این پوشه شوید:

```bash
cd eduflow
```

### ۶. اجرای سرور توسعه

سرور محلی را اجرا کنید:

```bash
python manage.py runserver
```

بعد از اجرای موفق، برنامه را در آدرس زیر باز کنید:

```text
http://127.0.0.1:8000/
```

برای متوقف کردن سرور، در همان ترمینال کلیدهای `Ctrl + C` را فشار دهید.

## اجرای migrationها

اگر پروژه برای اولین بار اجرا می‌شود یا مدل‌ها تغییر کرده‌اند، از داخل پوشه `eduflow` این دستورات را اجرا کنید:

```bash
python manage.py makemigrations
python manage.py migrate
```

## ساخت کاربر مدیر

برای ورود به پنل مدیریت، ابتدا migrationها را اجرا و سپس یک کاربر مدیر بسازید:

```bash
python manage.py createsuperuser
```

پس از اجرای سرور، پنل مدیریت از این آدرس در دسترس است:

```text
http://127.0.0.1:8000/admin/
```

## ساختار اصلی پروژه

```text
EduFlow/
├── eduflow/
│   ├── academy/       # مدل‌های دوره، درس و ثبت‌نام
│   ├── users/         # مدل کاربر سفارشی
│   ├── eduflow/       # تنظیمات و URLهای پروژه
│   └── manage.py      # ابزار مدیریت Django
└── README.md
```

## عیب‌یابی

### خطای تداخل `auth.User` و `users.User`

این پروژه از مدل کاربر سفارشی `users.User` استفاده می‌کند. اگر هنگام اجرای `runserver` یا `check` خطایی مانند `fields.E304` درباره تداخل `auth.User` و `users.User` مشاهده کردید، در فایل `eduflow/eduflow/settings.py` این تنظیم را اضافه کنید:

```python
AUTH_USER_MODEL = 'users.User'
```

این تنظیم باید قبل از اجرای migrationهای اصلی پروژه انجام شود. بعد از آن، در صورت نیاز دستورات migration را اجرا کنید:

```bash
python manage.py makemigrations
python manage.py migrate
```

### دستور `python manage.py` پیدا نمی‌شود

بررسی کنید که:

1. محیط مجازی فعال باشد.
2. در پوشه‌ای باشید که فایل `manage.py` در آن قرار دارد؛ در این پروژه این پوشه `eduflow` است.
3. دستورها را با Python همان محیط مجازی اجرا کنید.

## وضعیت پروژه

EduFlow در مرحله توسعه اولیه قرار دارد. مدل‌های اصلی و ثبت آن‌ها در پنل مدیریت آماده هستند و بخش‌های مربوط به viewها، احراز هویت و صفحات کاربری در حال توسعه‌اند.

## مجوز

برای این پروژه هنوز مجوزی تعیین نشده است.
