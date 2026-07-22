from django.urls import path

from . import views

app_name = "veterans"

urlpatterns = [
    # Головна сторінка
    path("", views.dashboard, name="dashboard"),

    # Реєстр осіб
    path("persons/", views.persons_list, name="persons_list"),

    # Додавання особи
    path("persons/add/", views.person_create, name="person_create"),

    # Редагування особи
    path(
        "persons/<int:pk>/edit/",
        views.person_update,
        name="person_update",
    ),

    # Видалення особи
    path(
        "persons/<int:pk>/delete/",
        views.person_delete,
        name="person_delete",
    ),
]