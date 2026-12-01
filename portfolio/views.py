from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Profile, Education, Skill, Project, Experience, ContactMessage

def home(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            naran_visitante=request.POST.get('naran_visitante'),
            email_visitante=request.POST.get('email_visitante'),
            assuntu=request.POST.get('assuntu'),
            mensajen=request.POST.get('mensajen'),
        )
        messages.success(request, 'Obrigadu! Ita-nia mensajen haruka ona ho susesu.')
        return redirect('/#contact')

    context = {
        'profile': Profile.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
    }
    return render(request, 'portfolio/index.html', context)
