# APTRANSCO Online Examination Application

This is a Django-based online examination system for APTRANSCO. It features user management, exam management, and question bank management.

## Prerequisites

- **Python 3.10+**
- **PostgreSQL 14+**
- **Virtualenv**

## Local Setup Instructions

### 1. Clone and Prepare the Environment

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install django psycopg2-binary requests passlib reportlab pycryptodome django-simple-captcha
```

### 2. Database Setup

1.  **Create Database**: Create a new PostgreSQL database named `aptrexam_db`.
2.  **Restore Data**: Restore the provided `examdb` dump.
    ```powershell
    # Example using psql (if the dump is in plain text or custom format)
    pg_restore -U postgres -d aptrexam_db examdb
    ```
3.  **Sync Sequences**: Because of the restore, database sequences may be out of sync. Run the following to sync them:
    ```sql
    -- Example sync for one table
    SELECT setval('aptrexam.quest_module_master_object_id_seq', (SELECT MAX(object_id) FROM aptrexam.quest_module_master));
    ```

### 3. Configuration

Update `core/settings.py` with your database credentials:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
    'aptrexam_db': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'aptrexam_db',
        'USER': 'your_postgres_user',
        'PASSWORD': 'your_password',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

### 4. Initialize Built-in Apps

Django's internal apps (sessions, admin) need their own tables in the `default` database (SQLite by default):

```bash
python manage.py migrate
```

### 5. Running the Project

Start the development server:

```bash
python manage.py runserver
```

Access the application at: `http://127.0.0.1:8000/login_exam`

---

## Testing Accounts

The following local test accounts have been created:

- **Admin Account**:
  - **User ID**: `admin_test`
  - **Password**: `admin123`
- **Student Account**:
  - **User ID**: `student_test`
  - **Password**: `student123`

---

## Project Documentation & Architecture

### Application Structure
- **`core/`**: Django project settings and root URL configuration.
- **`aptrexam_app/`**: Main application logic.
  - `models.py`: Contains raw SQL queries for database interaction. Note that this project **does not use Django ORM** for the primary `aptrexam_db` database.
  - `views.py`: Request handling, session management, and role-based access control.
  - `forms.py`: Django forms with custom validators and captcha integration.

### Security
- **Passwords**: Passwords sent from the frontend are encrypted and decrypted using AES-256 (CBC mode) before being checked against the database.
- **Session Management**: Custom session handling tracks `HTTP_USER_AGENT` and idle time (default 10 minutes).
- **Encryption Key**: Defined in `views.py` for password decryption.

### External Dependencies
- **SMS Gateway**: The app attempts to send SMS via APTRANSCO gateways. In local dev, these requests may fail or time out but are handled gracefully in the code.
- **Authentication API**: Certain users (comp_id=1) may trigger external credential checks against `192.168.0.153:5050`.

### PDF Generation
Results and question papers can be generated as PDFs using the `reportlab` library.
