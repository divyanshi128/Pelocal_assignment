from django.urls import path
from . import views

urlpatterns = [
    # Templates / UI
    path("", views.index_view, name="index"),
    path("add/", views.add_task_view, name="add_task"),

    # API endpoints
    path("api/tasks/", views.tasks_list_create, name="api_tasks"),
    path("api/tasks/<int:task_id>/", views.task_detail, name="api_task_detail"),

    # management-like endpoint to init DB (simple)
    path("manage/migrate_db/", views.migrate_db_http, name="migrate_db_http"),
]
