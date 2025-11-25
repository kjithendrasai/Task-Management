from django.urls import path
from . import views
from .views import ListViewExample,createform,deletetask,update

urlpatterns = [
path("index/", views.Index),
path("dlist/",ListViewExample.as_view(),name="startingpage"),
path("updatepage/<int:pk>/",update.as_view(),name="detail"),
path("createview/",createform.as_view(),name="tasks_crate"),
path("deletepage/<int:pk>/",deletetask.as_view(),name="delete"),
# path("searchlist/",views.taskslist,name = "searchlist"),
path("ask-ai/", views.ask_ai, name="ask_ai"),
]