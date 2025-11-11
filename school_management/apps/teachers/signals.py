from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group
from .models import Teacher
from faker import Faker

fake = Faker()

@receiver(post_save, sender=User)
def create_teacher_profile(sender, instance, created, **kwargs):
    if created and instance.groups.filter(name="Teacher").exists():
        Teacher.objects.create(
            user=instance,
            name=fake.name(),
            specialization=fake.job(),
            age=fake.random_int(min=25, max=60),
        )
        print(f"Teacher profile created for {instance.username}")