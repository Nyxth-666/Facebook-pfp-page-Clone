from django.contrib import messages
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CoverForm, PictureForm, PostForm, ProfileForm
from .models import Post, Profile, StoredFile

FRIENDS = ["Alex Cruz", "Maria Santos", "Juan Dela Cruz", "Sofia Reyes", "Ken Tan", "Lea Garcia"]


def get_profile():
    """This clone has a single profile, created on first visit."""
    return Profile.objects.first() or Profile.objects.create(first_name="Your", last_name="Name")


def profile(request):
    return render(request, "profiles/profile.html", {
        "profile": get_profile(),
        "posts": Post.objects.all()[:20],
        "post_form": PostForm(),
        "friends": FRIENDS,
    })


def edit_profile(request):
    profile = get_profile()
    form = ProfileForm(request.POST or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("profiles:profile")
    return render(request, "profiles/edit.html", {"form": form, "profile": profile})


@require_POST
def upload_image(request, kind):
    form_class = {"picture": PictureForm, "cover": CoverForm}.get(kind)
    if not form_class:
        raise Http404
    form = form_class(request.POST, request.FILES, instance=get_profile())
    if form.is_valid():
        form.save()
        messages.success(request, "Photo updated.")
    else:
        messages.error(request, form.errors[kind][0])
    return redirect("profiles:profile")


@require_POST
def add_post(request):
    form = PostForm(request.POST)
    if form.is_valid():
        form.save()
    return redirect("profiles:profile")


def media_file(request, name):
    """Serves images stored in the database (only used when DB_MEDIA=True)."""
    obj = get_object_or_404(StoredFile, name=name)
    response = HttpResponse(bytes(obj.data), content_type=obj.content_type)
    response["Cache-Control"] = "public, max-age=86400"
    return response