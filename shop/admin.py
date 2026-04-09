from django.contrib import admin
from .models import Course, Category

admin.site.site_header = "Course Shop Administration"
admin.site.site_title = "Course Shop Admin"
admin.site.index_title = "Administration Dashboard"

class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category')

class CoursesInLine(admin.TabularInline):
    model = Course
    exclude = ['created_at']
    extra = 1

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    fieldsets = [
        (None, {'fields': ['title']}),
        ('Dates', {
            'fields': ['created_at'],
            'classes': ['collapse']
        })
    ]
    inlines = [CoursesInLine]

admin.site.register(Course, CourseAdmin)
admin.site.register(Category, CategoryAdmin)