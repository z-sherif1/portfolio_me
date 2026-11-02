from django.urls import path
from .views import home, contact_view, ProjectDetailView, ProjectListView

urlpatterns = [
    path('', home , name='home'),
    path('contact/',contact_view, name='contact' ),
    path("projects/", ProjectListView.as_view(), name="projects"),
    path('projects/<slug:slug>/', ProjectDetailView.as_view(), name='project_detail')
]
