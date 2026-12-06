from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
    path("contact/", views.contact, name="contact"),
    # Old page addresses now jump to the matching section of the one-page site
    path("about/", views.section_redirect("about")),
    path("projects/", views.section_redirect("projects")),
]
