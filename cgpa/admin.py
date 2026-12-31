from django.contrib import admin
from .models import (
    MasterCourse,
    MasterComponent,
    MasterGradeCutoff,
    StudentCourse,
    StudentComponentMark,
    StudentGradeCutoff,
    SystemSettings,
)

admin.site.register(MasterCourse)
admin.site.register(MasterComponent)
admin.site.register(MasterGradeCutoff)
admin.site.register(StudentCourse)
admin.site.register(StudentComponentMark)
admin.site.register(StudentGradeCutoff)
admin.site.register(SystemSettings)