#!/bin/bash

echo "🚀 Creating Django + DRF School Management System..."
PROJECT_NAME="school_management"
APPS=("students" "courses" "departments" "teachers" "attendance" "homework" "exams" "grades")
APP_DIR="apps"

echo "📌 Step 1: Create project folder"
mkdir $PROJECT_NAME
cd $PROJECT_NAME

echo "📌 Step 2: Creating virtual environment"
python3 -m venv venv
source venv/bin/activate

echo "📌 Step 3: Installing Django + DRF + PostgreSQL adapter"
pip install django djangorestframework psycopg2-binary python-dotenv

echo "📌 Step 4: Creating Django project"
django-admin startproject $PROJECT_NAME .

echo "📌 Step 5: Creating apps folder"
mkdir $APP_DIR

echo "📌 Step 6: Creating Django apps inside apps/"
for APP in "${APPS[@]}"
do
  echo "➡️ Creating app: $APP"
  # create empty folder 
  mkdir $APP_DIR/$APP
  django-admin startapp $APP $APP_DIR/$APP

  # create standard files inside each app
  touch $APP_DIR/$APP/serializers.py
  touch $APP_DIR/$APP/urls.py

  # update __init__.py to register namespace
  echo "" > $APP_DIR/$APP/urls.py
done

echo "✅ All apps created."

echo "📌 Step 7: Creating .env file for PostgreSQL"
cat <<EOF > .env
DB_NAME=schooldb
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
EOF

echo "✅ .env created."

echo "📌 Step 8: Configure Django settings for PostgreSQL"

SETTINGS_FILE="$PROJECT_NAME/settings.py"

# Enable apps in INSTALLED_APPS
echo "
# Auto-generated apps
INSTALLED_APPS += [
    'rest_framework',
" >> $SETTINGS_FILE

for APP in "${APPS[@]}"
do
echo "    'apps.$APP'," >> $SETTINGS_FILE
done

echo "]" >> $SETTINGS_FILE

# Add dotenv loader + PostgreSQL config
cat <<EOF >> $SETTINGS_FILE

# ✅ Load environment variables
from dotenv import load_dotenv
import os
load_dotenv()

# ✅ Configure PostgreSQL database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv("DB_NAME"),
        'USER': os.getenv("DB_USER"),
        'PASSWORD': os.getenv("DB_PASSWORD"),
        'HOST': os.getenv("DB_HOST"),
        'PORT': os.getenv("DB_PORT"),
    }
}

# ✅ DRF Default Settings
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}
EOF

echo "✅ PostgreSQL configuration added to settings.py"

echo "📌 Step 9: Migrating database"
python manage.py migrate

echo "🎉 DONE! Django School Project created successfully."
echo "➡️ Activate environment with: source venv/bin/activate"
echo "➡️ Run server with: python manage.py runserver"
