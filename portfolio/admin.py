from django.contrib import admin

from .models import (Certification, ContactMessage, Profile, Project, Publication,
                     Service, Skill, TimelineItem)

admin.site.site_header = "Portfolio admin"
admin.site.site_title = "Portfolio admin"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "location")

    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "featured", "order")
    list_editable = ("featured", "order")
    list_filter = ("category", "featured")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "summary", "tech_stack")


@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ("title", "venue", "status", "first_author", "order")
    list_editable = ("status", "order")


@admin.register(TimelineItem)
class TimelineItemAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "kind", "period", "order")
    list_editable = ("order",)
    list_filter = ("kind",)


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "date", "order")
    list_editable = ("order",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order")
    list_editable = ("order",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "order")
    list_editable = ("order",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "sent", "read")
    list_filter = ("read",)
    list_editable = ("read",)
    readonly_fields = ("name", "email", "message", "sent")
