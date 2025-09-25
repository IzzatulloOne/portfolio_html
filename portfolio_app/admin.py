from django.contrib import admin
from .models import Profile, Experience, Project, Skill, Education,ContactMessage

admin.site.register(Profile)
admin.site.register(Experience)
admin.site.register(Project)
admin.site.register(Skill)
admin.site.register(Education)
admin.site.register(ContactMessage)

