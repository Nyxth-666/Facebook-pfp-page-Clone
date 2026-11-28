from django import forms
from .models import Profile, Post

MAX_SIZE = 2 * 1024 * 1024  # 2 MB


def check_size(image):
    if image and image.size > MAX_SIZE:
        raise forms.ValidationError("Image must be 2 MB or smaller.")
    return image


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "first_name", "last_name", "bio", "works_at",
            "studied_at", "lives_in", "from_city", "relationship",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "input"


class PictureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["picture"]

    def clean_picture(self):
        return check_size(self.cleaned_data.get("picture"))


class CoverForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["cover"]

    def clean_cover(self):
        return check_size(self.cleaned_data.get("cover"))


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={
                "rows": 2, "class": "composer-input", "placeholder": "What's on your mind?"}),
        }