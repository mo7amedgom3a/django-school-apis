import os
import sys
import django

# Add the parent directory to the Python path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_management.settings")
django.setup()

from django.contrib.auth.models import Group

# Group.objects.get_or_create(name="Teacher")
# Group.objects.get_or_create(name="Student")
# Group.objects.get_or_create(name="Admin")

# assign roles to users
from django.contrib.auth.models import User

# user = User.objects.create_user(username="mohamed-gomaa", password="1234")
# user.groups.add(Group.objects.get(name="Admin"))

# user = User.objects.create_user(username="ahmed-ali", password="1234")
# user.groups.add(Group.objects.get(name="Teacher"))

user = User.objects.create_user(username="mohamed-gom3a-7moda", password="1234")
user.groups.add(Group.objects.get(name="Student"))
