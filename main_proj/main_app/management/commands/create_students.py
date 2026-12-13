from django.core.management.base import BaseCommand
from main_app.models import *
from faker import Faker
from django.db import transaction


class Command(BaseCommand):

    def handle(self, *args, **kwargs):
        fake = Faker()

        classroom = Classroom.objects.get(name="Python Backend")

        students = []

        for i in range(100):
            students.append(
                Student(
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    age=fake.random_int(min=18, max=40),
                    classroom=classroom
                )
            )

        Student.objects.bulk_create(students)

        print("100 students created successfully!")

        try:
            with transaction.atomic():
                student1 = Student.objects.create(
                    first_name="Nika",
                    last_name="Kapanadze",
                    age=22,
                    classroom=classroom
                )

                student2 = Student.objects.create(
                    first_name="Ana",
                    last_name="Test",
                    age="invalid",
                    classroom=classroom
                )

        except Exception as e:
            print("Transaction failed:", e)
