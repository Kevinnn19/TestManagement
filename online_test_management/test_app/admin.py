from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import StudentUser, Subject, Topic, Test, Question

class StudentUserAdmin(UserAdmin):
    model = StudentUser
    list_display = ('full_name', 'email', 'age', 'gender', 'mobile_no', 'dob', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('gender', 'is_staff', 'is_active')
    
    fieldsets = (
        ('Login Credentials', {'fields': ('email', 'password')}),
        ('Personal Information', {'fields': ('full_name', 'age', 'gender', 'mobile_no', 'dob')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        ('Create User', {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'age', 'gender', 'mobile_no', 'dob', 
                       'password1', 'password2', 'is_staff', 'is_active', 'is_superuser')}
        ),
    )
    
    search_fields = ('email', 'full_name', 'mobile_no')
    ordering = ('email',)
    readonly_fields = ('date_joined', 'last_login')

admin.site.register(StudentUser, StudentUserAdmin)

# Registering Subject, Topic, Test, and Question models
@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'subject')
    list_filter = ('subject',)
    search_fields = ('name',)

@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'topic', 'duration')
    list_filter = ('topic',)
    search_fields = ('title',)

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'test')
    search_fields = ('text',)

from django.contrib import admin
from .models import TestResult

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'test', 'score', 'total_questions', 'date_taken')
    search_fields = ('student__username', 'test__title')
    list_filter = ('test', 'date_taken')

