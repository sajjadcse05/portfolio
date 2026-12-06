import datetime

from django.conf import settings

from .models import Profile


def site(request):
    return {"profile": Profile.objects.first(), "YEAR": datetime.date.today().year,
            "CONTACT_FORM_ENABLED": settings.CONTACT_FORM_ENABLED}
