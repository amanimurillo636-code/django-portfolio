from django.contrib import admin
from django.db import models
from .models import Student, Portfolio, Project

admin.site.register(Student)
admin.site.register(Portfolio)
admin.site.register(Project)
