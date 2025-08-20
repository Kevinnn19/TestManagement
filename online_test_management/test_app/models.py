from django.contrib.auth.models import AbstractUser, BaseUserManager, Group, Permission
from django.db import models

class StudentUserManager(BaseUserManager):
    def create_user(self, email, full_name, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        extra_fields.setdefault("is_active", True)  # Ensure the user is active by default
        user = self.model(email=email, full_name=full_name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        return self.create_user(email, full_name, password, **extra_fields)

class StudentUser(AbstractUser):
    username = None  # Remove username field
    full_name = models.CharField(max_length=255)
    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')], blank=True)
    email = models.EmailField(unique=True)
    mobile_no = models.CharField(max_length=15, blank=True)
    dob = models.DateField(null=True, blank=True)  

    groups = models.ManyToManyField(Group, related_name="student_users", blank=True)
    user_permissions = models.ManyToManyField(Permission, related_name="student_users_permissions", blank=True)

    USERNAME_FIELD = 'email'  # Use email instead of username
    REQUIRED_FIELDS = ['full_name']

    objects = StudentUserManager()  # Use the custom manager

    def __str__(self):
        return self.full_name


class Subject(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Topic(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="topics")
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.subject.name} - {self.name}"


class Test(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="tests")
    title = models.CharField(max_length=255, unique=True)  # Ensure unique test titles
    duration = models.PositiveIntegerField(help_text="Duration in minutes")

    def __str__(self):
        return f"{self.title} ({self.topic.subject.name} - {self.topic.name})"


class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField()
    option1 = models.CharField(max_length=255)
    option2 = models.CharField(max_length=255)
    option3 = models.CharField(max_length=255)
    option4 = models.CharField(max_length=255)
    correct_option = models.IntegerField(
        choices=[(1, 'Option 1'), (2, 'Option 2'), (3, 'Option 3'), (4, 'Option 4')]
    )  # Changed to IntegerField

    def __str__(self):
        return f"{self.test.title} - {self.text[:50]}..."


class TestResult(models.Model):
    student = models.ForeignKey(StudentUser, on_delete=models.CASCADE, related_name="test_results")
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    score = models.PositiveIntegerField()
    total_questions = models.PositiveIntegerField()
    date_taken = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.full_name} - {self.test.title} - {self.score}/{self.total_questions}"
