from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import ContactForm
from .models import Experience, Profile, Project, Skill


def index(request):
    profile = Profile.objects.first() or Profile(name="Your Name", headline="Your headline")
    return render(request, "core/index.html", {
        "profile": profile,
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
        "work": Experience.objects.filter(kind=Experience.WORK),
        "education": Experience.objects.filter(kind=Experience.EDU),
    })


@require_POST
def contact(request):
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"
    if request.POST.get("website"):  # honeypot: bots fill this hidden field
        ok, errors = True, {}
    else:
        form = ContactForm(request.POST)
        ok = form.is_valid()
        errors = {} if ok else {k: v[0] for k, v in form.errors.items()}
        if ok:
            form.save()
    if is_ajax:
        return JsonResponse({"ok": ok, "errors": errors}, status=200 if ok else 400)
    if ok:
        messages.success(request, "Thanks! Your message has been sent.")
    else:
        messages.error(request, "Please check the form and try again.")
    return redirect("/#contact")
