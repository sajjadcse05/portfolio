from django.db import models


def _split(text):
    return [t.strip() for t in text.split(",") if t.strip()]


class Profile(models.Model):
    """Your personal info. Only the first Profile is used by the site."""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150, help_text="Shown under your name, e.g. CSE / IT Engineer · Django Developer")
    intro = models.TextField(help_text="One or two sentences for the top of the page")
    about = models.TextField(help_text="About-me text. Leave a blank line between paragraphs.")
    location = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    twitter = models.URLField("X (Twitter)", blank=True)
    facebook = models.URLField(blank=True)
    photo = models.FileField(upload_to="profile/", blank=True, help_text="Your photo (used for the round logo, and in the hero if there's no cut-out)")
    photo_cutout = models.FileField(upload_to="profile/", blank=True,
                                    help_text="Optional PNG of you with the background removed. Shown big in the hero.")
    cv = models.FileField(upload_to="cv/", blank=True, help_text="Your CV as a PDF. Shows a 'Download CV' button.")
    open_to_work = models.BooleanField(default=True, help_text="Shows an 'Open to work' badge")

    def __str__(self):
        return self.name


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("Django", "Django"),
        ("Full Stack", "Full Stack"),
        ("Frontend", "Frontend"),
        ("Machine Learning", "Machine Learning"),
    ]
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="Django")
    summary = models.CharField(max_length=300)
    description = models.TextField()
    tech_stack = models.CharField(max_length=200, help_text="Comma-separated, e.g. Django, React")
    image = models.FileField(upload_to="projects/", blank=True, help_text="Optional screenshot")
    link = models.URLField("Source code URL", blank=True)
    live_url = models.URLField("Live demo URL", blank=True)
    featured = models.BooleanField(default=False, help_text="Featured projects are shown large at the top")
    order = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return _split(self.tech_stack)


class Publication(models.Model):
    STATUS_CHOICES = [("accepted", "Accepted"), ("presented", "Presented"), ("published", "Published")]
    title = models.CharField(max_length=300)
    venue = models.CharField(max_length=100, help_text="e.g. IEEE CSDE 2026")
    place = models.CharField(max_length=100, blank=True)
    dates = models.CharField(max_length=60, blank=True, help_text="e.g. 1–3 Nov 2026")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="accepted")
    first_author = models.BooleanField(default=False)
    summary = models.TextField()
    key_result = models.TextField(blank=True)
    tags = models.CharField(max_length=200, blank=True, help_text="Comma-separated")
    authors = models.TextField(help_text="Comma-separated, in paper order")
    link = models.URLField(blank=True, help_text="Link to the paper, if available")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title

    @property
    def tag_list(self):
        return _split(self.tags)

    @property
    def author_list(self):
        return _split(self.authors)

    @property
    def status_steps(self):
        reached = [c for c, _ in self.STATUS_CHOICES].index(self.status)
        return [(label, i <= reached) for i, (_, label) in enumerate(self.STATUS_CHOICES)]


class TimelineItem(models.Model):
    KIND_CHOICES = [("experience", "Experience"), ("education", "Education")]
    kind = models.CharField(max_length=20, choices=KIND_CHOICES)
    period = models.CharField(max_length=40, help_text="e.g. 2022 – Present")
    title = models.CharField(max_length=150, help_text="Job title or degree")
    organization = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["kind", "order"]

    def __str__(self):
        return f"{self.title} – {self.organization}"


class Certification(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    date = models.CharField(max_length=40, blank=True, help_text="e.g. Jul 2026")
    duration = models.CharField(max_length=40, blank=True, help_text="e.g. 360 hours")
    description = models.TextField(blank=True)
    link = models.URLField(blank=True, help_text="Link to the certificate, if available")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Service(models.Model):
    """'What I do' cards in the About section."""
    title = models.CharField(max_length=80)
    description = models.CharField(max_length=250)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Skill(models.Model):
    name = models.CharField(max_length=60)
    level = models.PositiveIntegerField(default=80, help_text="Not shown on the site")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    sent = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-sent"]

    def __str__(self):
        return f"{self.name} <{self.email}>"
