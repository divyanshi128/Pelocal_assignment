// client-side JS used by index and add pages
// helper to read csrftoken from cookies
function getCookie(name) {
  const cookies = document.cookie ? document.cookie.split(';') : [];
  for (let c of cookies) {
    c = c.trim();
    if (c.startsWith(name + '=')) {
      return decodeURIComponent(c.substring(name.length + 1));
    }
  }
  return null;
}
async function jsonFetch(url, method = "GET", data = null) {
  const options = { method, headers: {} };
  if (data) {
    options.headers['Content-Type'] = 'application/json';
    options.body = JSON.stringify(data);
  }
  // Set CSRF header for unsafe HTTP methods
  if (['POST','PUT','PATCH','DELETE'].includes(method.toUpperCase())) {
    const csrftoken = getCookie('csrftoken');
    if (csrftoken) options.headers['X-CSRFToken'] = csrftoken;
  }
  const res = await fetch(url, options);
  const text = await res.text();
  try {
    const parsed = JSON.parse(text);
    return { ok: res.ok, status: res.status, data: parsed };
  } catch (e) {
    return { ok: res.ok, status: res.status, data: text };
  }
}

document.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('tasks-body')) {
    loadTasks();
  }
  const addForm = document.getElementById('add-form');
  if (addForm) {
    addForm.addEventListener('submit', async function (e) {
      e.preventDefault();
      const fd = new FormData(addForm);
      const payload = {
        title: fd.get('title'),
        description: fd.get('description'),
        due_date: fd.get('due_date') || null,
        status: fd.get('status') || 'pending'
      };
      const res = await jsonFetch('/api/tasks/', 'POST', payload);
      if (res.ok) {
        alert('Created');
        window.location = '/';
      } else {
        alert('Error: ' + JSON.stringify(res.data));
      }
    });
  }
});

async function loadTasks() {
  const body = document.getElementById('tasks-body');
  body.innerHTML = "<tr><td colspan='6'>Loading...</td></tr>";
  const res = await jsonFetch('/api/tasks/');
  if (!res.ok) {
    body.innerHTML = "<tr><td colspan='6'>Error loading tasks</td></tr>";
    return;
  }
  const tasks = res.data.tasks || [];
  if (tasks.length === 0) {
    body.innerHTML = "<tr><td colspan='6'>No tasks</td></tr>";
    return;
  }
  body.innerHTML = '';
  for (const t of tasks) {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${t.id}</td>
      <td>${escapeHtml(t.title)}</td>
      <td>${escapeHtml(t.description || '')}</td>
      <td>${t.due_date || ''}</td>
      <td>${t.status || ''}</td>
      <td>
        <button onclick="deleteTask(${t.id})">Delete</button>
        <button onclick="toggleStatus(${t.id}, '${t.status}')">Toggle Status</button>
      </td>
    `;
    body.appendChild(tr);
  }
}

async function deleteTask(id) {
  if (!confirm('Delete task #' + id + '?')) return;
  const res = await jsonFetch(`/api/tasks/${id}/`, 'DELETE');
  if (res.ok) {
    alert('Deleted');
    loadTasks();
  } else {
    alert('Error: ' + JSON.stringify(res.data));
  }
}

async function toggleStatus(id, current) {
  const newStatus = current === 'done' ? 'pending' : 'done';
  const res = await jsonFetch(`/api/tasks/${id}/`, 'PUT', { status: newStatus });
  if (res.ok) {
    loadTasks();
  } else {
    alert('Error toggling status');
  }
}

function escapeHtml(s) {
  if (!s) return '';
  return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}
