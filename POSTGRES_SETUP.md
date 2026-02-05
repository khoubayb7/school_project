# PostgreSQL Setup Instructions for Windows

## Option 1: Using Docker (Recommended)

If you have Docker Desktop installed:

```powershell
cd backend\infrastructure
docker-compose up -d
```

The database will be available at `localhost:5432` with:
- User: `school_user`
- Password: `schoolpass`
- Database: `school_db`

## Option 2: Manual PostgreSQL Installation

### Step 1: Download PostgreSQL
1. Visit https://www.postgresql.org/download/windows/
2. Click on "Download the installer"
3. Choose PostgreSQL 15 (latest stable version)
4. Run the installer

### Step 2: During Installation
- Default port: 5432 ✓
- Set password to: `schoolpass`
- Create superuser (postgres account optional)
- Keep other defaults

### Step 3: Create Database
After installation, open Command Prompt/PowerShell and run:

```powershell
psql -U postgres -c "CREATE USER school_user WITH PASSWORD 'schoolpass';"
psql -U postgres -c "CREATE DATABASE school_db OWNER school_user;"
```

### Step 4: Run Django Migrations

```powershell
cd c:\Users\khoub\OneDrive\Bureau\school_project
.\.venv\Scripts\activate
python manage.py migrate --settings=school_project.settings
```

## Verify Connection

Test if Django can connect to PostgreSQL:

```powershell
python manage.py dbshell --settings=school_project.settings
```

If successful, you should see the PostgreSQL prompt: `school_db=>`

Type `\q` to exit.

## Troubleshooting

If you see "connection refused":
- Make sure PostgreSQL service is running (Services > postgresql-x64-15)
- Check firewall settings
- Verify credentials in `backend/school_project/settings.py`

If you see "psql not found":
- PostgreSQL might not be in PATH. Add: `C:\Program Files\PostgreSQL\15\bin` to your system PATH
- Restart terminal/IDE after adding to PATH
