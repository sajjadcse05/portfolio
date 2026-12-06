from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Certification, Project, Publication, Service, Skill, TimelineItem


def home(request, form=None):
    projects = Project.objects.all()
    return render(request, "portfolio/home.html", {
        "project_count": len(projects),
        "featured": [p for p in projects if p.featured],
        "other_projects": [p for p in projects if not p.featured],
        "publications": Publication.objects.all(),
        "experience": TimelineItem.objects.filter(kind="experience"),
        "education": TimelineItem.objects.filter(kind="education"),
        "certifications": Certification.objects.all(),
        "services": Service.objects.all(),
        "skills": Skill.objects.all(),
        "form": form or ContactForm(),
    })


def project_detail(request, slug):
    return render(request, "portfolio/project_detail.html", {
        "project": get_object_or_404(Project, slug=slug),
    })


def contact(request):
    if request.method != "POST":
        return redirect("/#contact")
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Thanks! Your message has been sent. I'll get back to you soon.")
        return redirect("/#contact")
    # Show the page again with the errors
    return home(request, form=form)


def section_redirect(anchor):
    return lambda request: redirect(f"/#{anchor}")
