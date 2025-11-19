import json
import logging
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed, HttpResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from . import db

logger = logging.getLogger(__name__)

# Ensure DB exists on import (safe)
db.init_db()

# -----------------
# Template Views
# -----------------
def index_view(request):
    """
    Renders the task list template. The template will call /api/tasks/ to load.
    """
    return render(request, "todo/index.html")

def add_task_view(request):
    return render(request, "todo/add_task.html")

# -----------------
# API Views
# -----------------
@require_http_methods(["GET", "POST"])
def tasks_list_create(request):
    try:
        if request.method == "GET":
            tasks = db.fetch_all_tasks()
            return JsonResponse({"tasks": tasks}, status=200)
        elif request.method == "POST":
            try:
                payload = json.loads(request.body.decode("utf-8"))
            except Exception:
                return HttpResponseBadRequest("Invalid JSON")
            title = payload.get("title")
            if not title:
                return HttpResponseBadRequest("title is required")
            desc = payload.get("description", "")
            due_date = payload.get("due_date")
            status = payload.get("status", "pending")
            task_id = db.create_task(title, desc, due_date, status)
            task = db.fetch_task(task_id)
            return JsonResponse(task, status=201)
    except Exception as e:
        logger.exception("Error in tasks_list_create")
        return JsonResponse({"error": "internal_server_error"}, status=500)

@require_http_methods(["GET", "PUT", "DELETE"])
@csrf_exempt  # PUT/DELETE from fetch; for production handle CSRF properly
def task_detail(request, task_id):
    try:
        if request.method == "GET":
            task = db.fetch_task(task_id)
            if not task:
                return JsonResponse({"error": "not_found"}, status=404)
            return JsonResponse(task, status=200)
        elif request.method == "PUT":
            try:
                payload = json.loads(request.body.decode("utf-8"))
            except Exception:
                return HttpResponseBadRequest("Invalid JSON")
            success = db.update_task(
                task_id,
                title=payload.get("title"),
                description=payload.get("description"),
                due_date=payload.get("due_date"),
                status=payload.get("status"),
            )
            if not success:
                return JsonResponse({"error": "not_found_or_no_changes"}, status=404)
            task = db.fetch_task(task_id)
            return JsonResponse(task, status=200)
        elif request.method == "DELETE":
            success = db.delete_task(task_id)
            if not success:
                return JsonResponse({"error": "not_found"}, status=404)
            return JsonResponse({"deleted": True}, status=200)
    except Exception:
        logger.exception("Error in task_detail")
        return JsonResponse({"error": "internal_server_error"}, status=500)

# A simple HTTP endpoint to call migrate_db if you don't want manage command
def migrate_db_http(request):
    try:
        db.init_db()
        return HttpResponse("migrated")
    except Exception:
        logger.exception("Error migrating DB")
        return HttpResponse("error", status=500)
