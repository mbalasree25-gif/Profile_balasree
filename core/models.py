from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    headline = models.CharField(max_length=150, help_text="e.g. Full-Stack Developer & Designer")
    tagline = models.CharField(max_length=250, blank=True)
    about = models.TextField(blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="resume/", blank=True, help_text="PDF shown as Download CV button")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=100, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    instagram = models.URLField(blank=True)

    def __str__(self):
        return self.name

    @property
    def initials(self):
        return "".join(p[0] for p in self.name.split()[:2]).upper() or "ME"


class Skill(models.Model):
    name = models.CharField(max_length=60)
    category = models.CharField(max_length=60, default="General")
    level = models.PositiveSmallIntegerField(default=80, help_text="0 - 100")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    tech = models.CharField(max_length=250, blank=True, help_text="Comma separated, e.g. Django, SQLite, JS")
    image = models.ImageField(upload_to="projects/", blank=True)
    live_url = models.URLField(blank=True)
    repo_url = models.URLField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech.split(",") if t.strip()]


class Experience(models.Model):
    WORK, EDU = "work", "edu"
    KIND_CHOICES = [(WORK, "Work"), (EDU, "Education")]

    kind = models.CharField(max_length=4, choices=KIND_CHOICES, default=WORK)
    title = models.CharField(max_length=120, help_text="Role or degree")
    organization = models.CharField(max_length=120)
    period = models.CharField(max_length=60, help_text="e.g. 2022 - Present")
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return f"{self.title} @ {self.organization}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField(max_length=3000)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject or self.message[:40]}"
