from django.core.management.base import BaseCommand
from core.models import Experience, Profile, Project, Skill


class Command(BaseCommand):
    help = "Create placeholder content (only if the database is empty). Edit it later in /admin/."

    def handle(self, *args, **opts):
        if Profile.objects.exists():
            self.stdout.write("Profile already exists - nothing seeded.")
            return
        Profile.objects.create(
            name="Your Name", headline="Full-Stack Developer & Creative Thinker",
            tagline="I design and build clean, fast, minimal web experiences.",
            about="Write a short story about yourself here: who you are, what you build, and what drives you. "
                  "Edit this text from the admin panel.",
            email="you@example.com", phone="+91 00000 00000", location="Andhra Pradesh, India",
            github="https://github.com/", linkedin="https://linkedin.com/",
        )
        for i, (n, c, l) in enumerate([("Python", "Backend", 90), ("Django", "Backend", 85), ("SQL", "Backend", 80),
                                       ("HTML & CSS", "Frontend", 90), ("JavaScript", "Frontend", 80), ("Git", "Tools", 85)]):
            Skill.objects.create(name=n, category=c, level=l, order=i)
        Project.objects.create(title="Sample Project", tech="Django, SQLite, JavaScript", order=1,
                               description="A short description of what this project does and the problem it solves.")
        Experience.objects.create(kind="work", title="Your Role", organization="Company", period="2024 - Present",
                                  description="What you did and achieved.", order=1)
        Experience.objects.create(kind="edu", title="Your Degree", organization="Your College", period="2020 - 2024", order=2)
        self.stdout.write(self.style.SUCCESS("Demo content created."))
