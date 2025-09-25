from django.shortcuts import render
from .models import Profile, Experience, Project, Skill, Education, ContactMessage

def home(request):
    profile = Profile.objects.first()
    experiences = Experience.objects.filter(profile=profile)
    projects = Project.objects.filter(profile=profile)
    skills = Skill.objects.filter(profile=profile)
    educations = Education.objects.filter(profile=profile)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, message=message)
        success_message = "Your message has been sent successfully!"
        return render(request, 'home.html', {
            'profile': profile,
            'experiences': experiences,
            'projects': projects,
            'skills': skills,
            'educations': educations,
            'success_message': success_message
        })
    
    return render(request, 'index.html', {
        'profile': profile,
        'experiences': experiences,
        'projects': projects,
        'skills': skills,
        'educations': educations
    })