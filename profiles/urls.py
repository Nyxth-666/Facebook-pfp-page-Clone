from django.urls import path
from . import views

app_name = "profiles"

urlpatterns = [
    path("", views.profile, name="profile"),
    path("edit/", views.edit_profile, name="edit"),
    path("post/", views.add_post, name="add_post"),
    path("upload/<str:kind>/", views.upload_image, name="upload"),
    path("files/<path:name>", views.media_file, name="media"),
]