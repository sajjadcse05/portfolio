from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path("", include("portfolio.urls")),
    # Your photo and project screenshots. Served by Django both locally and on
    # Vercel (there are only a few small files).
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]

# The admin only works on your PC: Vercel can't save changes.
if not settings.ON_VERCEL:
    urlpatterns.insert(0, path("admin/", admin.site.urls))
