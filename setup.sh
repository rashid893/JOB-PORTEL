#!/bin/bash
# JobPortal – One-Command Setup Script
# Usage: bash setup.sh

set -e

echo ""
echo "╔══════════════════════════════════════╗"
echo "║       JobPortal Setup Script         ║"
echo "╚══════════════════════════════════════╝"
echo ""

# 1. Virtual environment
if [ ! -d "venv" ]; then
    echo "→ Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate

# 2. Install dependencies
echo "→ Installing Python dependencies..."
pip install -r requirements.txt -q

# 3. .env file
if [ ! -f ".env" ]; then
    echo "→ Creating .env from example..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env with your database credentials before continuing!"
    echo "   nano .env"
    echo ""
    read -p "Press Enter once you've configured .env..."
fi

# 4. Migrations
echo "→ Running migrations..."
python manage.py makemigrations accounts
python manage.py makemigrations companies
python manage.py makemigrations jobs
python manage.py makemigrations applications
python manage.py makemigrations core
python manage.py migrate

# 5. Seed data
echo "→ Seeding initial data..."
python manage.py seed_data

# 6. Static files
echo "→ Collecting static files..."
python manage.py collectstatic --noinput -v 0

echo ""
echo "╔══════════════════════════════════════╗"
echo "║         ✅ Setup Complete!           ║"
echo "╚══════════════════════════════════════╝"
echo ""
echo "  Admin: http://127.0.0.1:8000/admin/"
echo "  Email: admin@jobportal.com"
echo "  Pass:  admin123"
echo ""
echo "  Start server: python manage.py runserver"
echo ""
