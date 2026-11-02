from django.db import models
from django.utils.text import slugify

# Create your models here.

# My Profile
class Profile(models.Model):
    name = models.CharField( max_length=150)
    title = models.CharField( max_length=150)
    tagline = models.CharField( max_length=150)

    about = models.TextField()

    email = models.EmailField(max_length=254)
    location = models.CharField( max_length=50, blank=True)

    profile_image = models.ImageField(upload_to='profile/',blank=True,null=True ,height_field=None, width_field=None, max_length=None)

    resume = models.FileField(upload_to='resume/', max_length=100, blank=True,null=True)

    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)

    available_for_work = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# =========================
# Skill Categories
# =========================
class SkillCategory(models.Model):
    name = models.CharField(max_length=150)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order','name']

    def __str__(self):
        return self.name


# =========================
# Skills
# =========================
class Skill(models.Model):
    category = models.ForeignKey(
        SkillCategory,
        on_delete=models.CASCADE,
        related_name='skills'
    )

    name = models.CharField(max_length=100)
    proficiency = models.PositiveSmallIntegerField(
        default=70,
        help_text='Value between 0 and 100'
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

# # =========================
# Projects
# =========================

class Project(models.Model):
    title = models.CharField(max_length=150)

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    short_description = models.CharField(max_length=250)
    description = models.TextField()

    thumbnail = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True
    )

    technologies = models.CharField(
        max_length=300,
        help_text='Example: Django, Python, PostgreSQL'
    )

    github_url = models.URLField(blank=True)
    live_demo_url = models.URLField(blank=True)

    featured = models.BooleanField(default=False)
    published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-featured', '-created_at']

# ------------------------------------------
# project images
class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='projects/gallery/'
    )

    caption = models.CharField(
        max_length=150,
        blank=True
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.project.title} Image'


# =========================
# Education
# =========================

class Education(models.Model):
    institution = models.CharField(max_length=150)
    degree = models.CharField(max_length=150)
    field_of_study = models.CharField(max_length=150)

    start_date = models.DateField()
    end_date = models.DateField(
        blank=True,
        null=True
    )

    currently_studying = models.BooleanField(default=False)

    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return self.institution

    
#  =========================
# Experience
# =========================

class Experience(models.Model):
    company = models.CharField(max_length=150)
    position = models.CharField(max_length=150)

    start_date = models.DateField()
    end_date = models.DateField(
        blank=True,
        null=True
    )

    currently_working = models.BooleanField(default=False)

    description = models.TextField()

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f'{self.position} - {self.company}'

# =========================
# Certificates
# =========================

class Certificate(models.Model):
    name = models.CharField(max_length=150)
    issuer = models.CharField(max_length=150)

    issue_date = models.DateField()

    credential_url = models.URLField(blank=True)

    certificate_file = models.FileField(
        upload_to='certificates/',
        blank=True,
        null=True
    )

    class Meta:
        ordering = ['-issue_date']

    def __str__(self):
        return self.name


# =========================
# Contact Messages
# =========================

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    subject = models.CharField(max_length=200)
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'