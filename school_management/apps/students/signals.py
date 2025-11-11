from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group
from .models import Student
from faker import Faker

fake = Faker()

@receiver(post_save, sender=User)
def create_student_profile(sender, instance, created, **kwargs):
    if created and instance.groups.filter(name="Student").exists():
        Student.objects.create(
            user=instance,
            fname=fake.first_name(),
            lname=fake.last_name(),
            gender=fake.random_element(elements=('Male', 'Female')),
            birth_date=fake.date_of_birth(minimum_age=10, maximum_age=20),
            enroll_date=fake.date_this_decade(),
            address=fake.address(),
            img_url=fake.image_url(),
        )
        print(f"Student profile created for {instance.username}")
