# JobPortal – Full-Stack Django Job Portal

A production-ready, modern job portal built with Django 5, PostgreSQL, Bootstrap 5, and custom CSS.
Inspired by LinkedIn Jobs, Indeed, and Rozee.pk.

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.12+
- PostgreSQL 14+
- pip

### 2. Clone / Extract Project
```bash
cd job_portal
```

### 3. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables
```bash
cp .env.example .env
# Edit .env with your database credentials and secret key
```

Minimum `.env` settings:
```
DEBUG=True
SECRET_KEY=your-very-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=job_portal_db
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### 6. Create PostgreSQL Database
```sql
CREATE DATABASE job_portal_db;
```

### 7. Run Migrations
```bash
python manage.py makemigrations accounts
python manage.py makemigrations companies
python manage.py makemigrations jobs
python manage.py makemigrations applications
python manage.py makemigrations core
python manage.py migrate
```

### 8. Seed Initial Data
```bash
python manage.py seed_data
```
This creates:
- 12 job categories
- 12 industries
- 45+ skills
- 12 locations
- 8 FAQs
- Superuser: `admin@jobportal.com` / `admin123`

### 9. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### 10. Run Development Server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

---

## 🌐 URLs

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/jobs/` | Job listings & search |
| `/jobs/<slug>/` | Job detail |
| `/jobs/post/` | Post a job (employer) |
| `/companies/` | Company listings |
| `/companies/<slug>/` | Company detail |
| `/applications/apply/<slug>/` | Apply for job |
| `/applications/saved/` | Saved jobs |
| `/applications/my-applications/` | My applications |
| `/dashboard/` | Auto-redirects by role |
| `/dashboard/candidate/` | Candidate dashboard |
| `/dashboard/employer/` | Employer dashboard |
| `/accounts/register/` | Registration |
| `/accounts/login/` | Login |
| `/accounts/profile/` | User profile |
| `/blog/` | Career blog |
| `/core/contact/` | Contact us |
| `/core/faq/` | FAQ page |
| `/admin/` | Django admin |

---

## 🏗️ Project Structure

```
job_portal/
├── job_portal/          # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/            # Users, candidates, employers, skills
├── companies/           # Company profiles, industries
├── jobs/                # Job postings, categories, locations
├── applications/        # Applications, saved jobs
├── core/                # Home, blog, FAQ, newsletter, contact
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   └── templatetags/
│       └── job_tags.py
├── blog/                # Blog views/urls (models in core)
├── dashboard/           # Role-based dashboards
├── templates/           # All HTML templates
│   ├── base.html
│   ├── accounts/
│   ├── applications/
│   ├── blog/
│   ├── companies/
│   ├── core/
│   ├── dashboard/
│   ├── errors/
│   ├── jobs/
│   └── partials/
├── static/
│   ├── css/main.css
│   └── js/main.js
├── media/               # Uploaded files
├── requirements.txt
├── .env.example
└── manage.py
```

---

## 👤 User Roles

### Candidate
- Register → Create profile → Upload resume → Apply to jobs → Track applications

### Employer
- Register → Create company profile → Post jobs → Review applicants → Update status

---

## ✨ Key Features

- **Custom User model** with role-based access (candidate/employer)
- **Job search** with keyword, location, category, type, salary filters
- **Job applications** with resume upload + cover letter
- **Saved/bookmarked jobs** for candidates
- **Candidate profiles** with education, experience, skills, certifications
- **Company profiles** with logo, description, active job listings
- **Employer dashboard** — post, edit, close jobs; manage applicants; update status
- **Candidate dashboard** — application tracking, profile completion meter
- **Email notifications** on application submit and status change
- **Blog / career resources** with categories
- **Contact form** and **FAQ** page
- **Newsletter** subscription
- **Custom 404/500** error pages
- **Admin panel** with full model management
- **Seed command** for instant demo data
- **Mobile-responsive** design with Bootstrap 5 + custom CSS
- **Production-ready** settings structure (WhiteNoise, decouple, DEBUG toggle)

---

## 🗄️ Database Models

| App | Models |
|-----|--------|
| accounts | User, CandidateProfile, EmployerProfile, Skill, Education, WorkExperience, Certification |
| companies | Company, Industry |
| jobs | Job, JobCategory, JobLocation, JobAlert |
| applications | JobApplication, SavedJob |
| core | BlogCategory, BlogPost, Testimonial, NewsletterSubscriber, ContactInquiry, FAQ |

---

## 📧 Email Setup (Gmail)

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
```

Generate an **App Password** from Google Account → Security → 2-Step Verification → App Passwords.

---

## 🚀 Production Deployment

```bash
# .env
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
SECRET_KEY=very-long-random-production-key

# Static files
python manage.py collectstatic

# Gunicorn
gunicorn job_portal.wsgi:application --bind 0.0.0.0:8000 --workers 3
```

Use **Nginx** as reverse proxy and **Let's Encrypt** for SSL.

---

## 🔑 Admin Login
After running `seed_data`:
- URL: http://127.0.0.1:8000/admin/
- Email: `admin@jobportal.com`
- Password: `admin123`

**Change this password immediately in production!**

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5.0, Python 3.12 |
| Database | PostgreSQL + psycopg2 |
| Frontend | Bootstrap 5, Custom CSS, Vanilla JS |
| Fonts | Plus Jakarta Sans + Sora (Google Fonts) |
| Icons | Font Awesome 6 |
| File Storage | Django FileField (local), django-storages (S3 ready) |
| Static Files | WhiteNoise |
| Forms | django-crispy-forms + crispy-bootstrap5 |
| Tags | django-taggit |
| Config | python-decouple |
| Server | Gunicorn |

---

## 📝 License
MIT License. Free to use for personal and commercial projects.
