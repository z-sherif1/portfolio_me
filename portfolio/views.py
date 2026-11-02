from django.shortcuts import render,redirect,get_object_or_404

from django.views.generic import DetailView,ListView

from .models import *
from .forms import ContactForm

# Create your views here.

def home(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    skill_categories = SkillCategory.objects.prefetch_related('skills')
    projects = Project.objects.filter(published=True, featured=True)
    educations = Education.objects.all()
    experiences = Experience.objects.all()
    certificates = Certificate.objects.all()

    context = {
        'profile':profile,
        'skills':skills,
        'skill_categories':skill_categories,
        'educations':educations,
        'experiences':experiences,
        'certificates':certificates,
        'projects':projects
    }

    return render(request, 'portfolio/home.html',context)

class ProjectListView(ListView):
    model=Project
    template_name='portfolio/projects.html'
    context_object_name = 'projects'

    def get_queryset(self):
        projects = Project.objects.filter(published=True)
        return projects
    

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request , 'portfolio/contact.html', {'form':form})


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/project_detail.html'
    slug_url_kwarg = 'slug'
    context_object_name = 'project'

    def get_queryset(self):
        project = Project.objects.filter(published=True)
        return project