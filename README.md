# Ex08 CAMU Schedule using Bootstrap
## Date:

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:
### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the <head> section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
## index.html
```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>CAMU Schedule - Saveetha Engineering College</title>

  <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
  <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script>
  <script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/js/bootstrap.min.js"></script>

  <link rel="stylesheet" href="{% static 'timetable/css/style.css' %}">
</head>
<body>

<div class="topbar">
  <div class="topbar-left">
    <button class="home-btn" title="Home">&#8962;</button>
    <span class="college-name">{{ college_name }}</span>
  </div>
  <div class="user-info">
    <div class="user-avatar">K</div>
    {{ student_name }} &nbsp; &#8964;
  </div>
</div>

<div class="layout">
  <div class="sidebar">
    <div class="logo-wrap">
      <img src="{% static 'timetable/images/logo.png' %}"
           alt="Saveetha Engineering College"
           class="sidebar-logo">
    </div>
    <nav>
      <a href="#">Reports</a>
      <a href="#">Progress report</a>
      <a href="#">Assessments</a>
      <a href="#">Holidays</a>
      <a href="{% url 'timetable:home' %}" class="active">Timetable</a>
      <a href="#">Teaching content</a>
      <a href="#">Leave</a>
      <a href="#">Services</a>
      <a href="#">Billing</a>
      <a href="#">Student counselling</a>
      <a href="#" class="has-arrow">Enrollment <span>&#8964;</span></a>
      <a href="#">Transcript</a>
      <a href="#">Activity</a>
    </nav>
  </div>

  <div class="main">

    <div class="profile-strip">
      <div class="profile-avatar">K</div>
      <div class="profile-info">
        <h3>{{ student_name }}</h3>
        <p>{{ college_name }}</p>
        <p>{{ semester }}</p>
      </div>
    </div>

    <!-- Title + Weekly Button -->
    <div class="row">
      <div class="col-xs-8">
        <div class="page-title">Timetable</div>
        <div class="semester-tag">{{ semester }}</div>
      </div>
      <div class="col-xs-4 text-right" style="padding-top:8px;">
        <button class="weekly-btn">Weekly schedule</button>
      </div>
    </div>
    <div class="date-nav">
      <a id="prevDay"
         href="{% if has_prev %}?day={{ prev_index }}{% else %}#{% endif %}"
         class="nav-btn {% if not has_prev %}disabled{% endif %}">&#8249;</a>

      <span class="date-label" id="dateLabel">
        {{ current_date|date:"j F Y" }}
      </span>

      <a id="nextDay"
         href="{% if has_next %}?day={{ next_index }}{% else %}#{% endif %}"
         class="nav-btn {% if not has_next %}disabled{% endif %}">&#8250;</a>
    </div>

    <div id="scheduleContainer">
      {% if sessions %}
        <table class="schedule-table">
          {% for session in sessions %}
          <tr>
            <td>
              <div class="subject-name">{{ session.subject.name }} ({{ session.subject.code }})</div>
              <div class="subject-meta">{{ session.time_display }} &nbsp; {{ session.teacher }}</div>
              {% if session.room %}
              <div class="subject-room">{{ session.room }}</div>
              {% endif %}
            </td>
          </tr>
          {% endfor %}
        </table>
      {% else %}
        <div class="empty-day">No classes scheduled for this day.</div>
      {% endif %}
    </div>

  </div>
</div>

<script>
  window.CURRENT_INDEX = {{ current_index }};
  window.TOTAL_DAYS    = {{ total_days }};
</script>

<script src="{% static 'timetable/js/script.js' %}"></script>

</body>
</html>
```
## style.css
```css
* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: #f4f6f9;
  color: #333;
}

.topbar {
  background: #fff;
  border-bottom: 1px solid #dce1e7;
  padding: 10px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 100;
  box-shadow: 0 1px 4px rgba(0,0,0,.06);
}
.topbar-left { display: flex; align-items: center; gap: 12px; }
.topbar .college-name { font-size: 16px; font-weight: 600; color: #1a2b4a; }
.topbar .home-btn {
  background: #1a73e8; color: #fff; border: none;
  border-radius: 6px; width: 36px; height: 36px;
  font-size: 18px; cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  transition: background .2s;
}
.topbar .home-btn:hover { background: #1558b0; }
.topbar .user-info {
  display: flex; align-items: center; gap: 8px;
  font-size: 14px; font-weight: 600; color: #1a2b4a; cursor: pointer;
}
.topbar .user-avatar {
  width: 34px; height: 34px; background: #1a73e8;
  border-radius: 50%; display: flex; align-items: center;
  justify-content: center; color: #fff; font-weight: 700; font-size: 14px;
}

.layout { display: flex; min-height: calc(100vh - 57px); }

.sidebar {
  width: 230px; background: #fff;
  border-right: 1px solid #dce1e7;
  flex-shrink: 0; padding-bottom: 20px;
}
.sidebar .logo-wrap {
  display: flex; justify-content: center; align-items: center;
  padding: 18px 20px 16px;
  border-bottom: 1px solid #eef0f3; margin-bottom: 10px;
}
.sidebar .sidebar-logo { width: 115px; height: 115px; object-fit: contain; }
.sidebar nav a {
  display: block; padding: 10px 22px;
  font-size: 14px; color: #4a5568; text-decoration: none;
  border-left: 3px solid transparent;
  transition: background .15s, color .15s;
}
.sidebar nav a:hover { background: #f0f4ff; color: #1a73e8; text-decoration: none; }
.sidebar nav a.active {
  background: #e8f0fe; color: #1a73e8;
  border-left-color: #1a73e8; font-weight: 600;
}
.sidebar nav a.has-arrow { display: flex; justify-content: space-between; align-items: center; }

.main { flex: 1; padding: 30px 36px; }

.profile-strip { display: flex; align-items: center; gap: 14px; margin-bottom: 26px; }
.profile-avatar {
  width: 52px; height: 52px; background: #c8d6ef;
  border-radius: 50%; display: flex; align-items: center;
  justify-content: center; font-size: 22px; color: #fff; font-weight: 700;
}
.profile-info h3 { margin: 0 0 2px; font-size: 16px; font-weight: 700; color: #1a2b4a; }
.profile-info p  { margin: 0; font-size: 13px; color: #6b7280; }

.page-title  { font-size: 22px; font-weight: 700; color: #1a2b4a; margin-bottom: 4px; }
.semester-tag { font-size: 13px; color: #6b7280; margin-bottom: 16px; }

.weekly-btn {
  background: #fff; border: 1px solid #cdd4df;
  border-radius: 20px; padding: 6px 18px;
  font-size: 13px; color: #374151; cursor: pointer;
  transition: background .15s;
}
.weekly-btn:hover { background: #f0f4ff; }

.date-nav {
  background: #eff2f7; border-radius: 8px;
  padding: 12px 20px; display: flex;
  align-items: center; justify-content: center;
  gap: 24px; margin-top: 14px; margin-bottom: 16px;
}
.date-nav a.nav-btn {
  background: none; border: none;
  font-size: 26px; cursor: pointer; color: #4a5568;
  padding: 2px 10px; border-radius: 4px;
  text-decoration: none; line-height: 1;
  transition: background .15s;
}
.date-nav a.nav-btn:hover { background: #dce3f0; }
.date-nav a.nav-btn.disabled {
  opacity: 0.3; pointer-events: none; cursor: not-allowed;
}
.date-nav .date-label {
  font-size: 18px; font-weight: 600; color: #1a2b4a;
  min-width: 200px; text-align: center;
}

.schedule-table {
  width: 100%; border-collapse: collapse;
  background: #fff; border-radius: 8px;
  overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,.06);
}
.schedule-table tr { border-bottom: 1px solid #eef0f3; transition: background .12s; }
.schedule-table tr:last-child { border-bottom: none; }
.schedule-table tr:hover { background: #f7f9ff; }
.schedule-table td { padding: 14px 20px; vertical-align: top; }
.subject-name  { font-size: 15px; font-weight: 600; color: #1a2b4a; margin-bottom: 3px; }
.subject-meta  { font-size: 12.5px; color: #6b7280; }
.subject-room  { font-size: 12px; color: #9ca3af; margin-top: 2px; }

.empty-day {
  text-align: center; padding: 50px 20px;
  color: #9ca3af; font-size: 15px;
  background: #fff; border-radius: 8px;
}
@media (max-width: 768px) {
  .sidebar { display: none; }
  .main { padding: 16px; }
  .topbar .college-name { font-size: 13px; }
  .date-nav .date-label { min-width: 140px; font-size: 15px; }
}
```
## script.js
```js
document.addEventListener('DOMContentLoaded', function () {
  var currentIndex = window.CURRENT_INDEX || 0;
  var totalDays    = window.TOTAL_DAYS    || 5;

  function fetchSchedule(idx) {
    fetch('/api/schedule/?day=' + idx)
      .then(function (res) { return res.json(); })
      .then(function (data) {
        currentIndex = idx;

        document.getElementById('dateLabel').textContent = data.date;

        var prevBtn = document.getElementById('prevDay');
        var nextBtn = document.getElementById('nextDay');

        if (data.has_prev) {
          prevBtn.classList.remove('disabled');
          prevBtn.onclick = function (e) { e.preventDefault(); fetchSchedule(idx - 1); };
        } else {
          prevBtn.classList.add('disabled');
          prevBtn.onclick = null;
        }

        if (data.has_next) {
          nextBtn.classList.remove('disabled');
          nextBtn.onclick = function (e) { e.preventDefault(); fetchSchedule(idx + 1); };
        } else {
          nextBtn.classList.add('disabled');
          nextBtn.onclick = null;
        }

        var container = document.getElementById('scheduleContainer');

        if (data.sessions.length === 0) {
          container.innerHTML = '<div class="empty-day">No classes scheduled for this day.</div>';
          return;
        }

        var rows = data.sessions.map(function (s) {
          var roomHtml = s.room ? '<div class="subject-room">' + s.room + '</div>' : '';
          return '<tr><td>' +
            '<div class="subject-name">' + s.name + '</div>' +
            '<div class="subject-meta">' + s.time + ' &nbsp; ' + s.teacher + '</div>' +
            roomHtml +
            '</td></tr>';
        }).join('');

        container.innerHTML = '<table class="schedule-table">' + rows + '</table>';

        window.history.pushState({day: idx}, '', '/?day=' + idx);
      })
      .catch(function (err) {
        console.error('Schedule fetch error:', err);
      });
  }

  var prevBtn = document.getElementById('prevDay');
  var nextBtn = document.getElementById('nextDay');

  prevBtn.addEventListener('click', function (e) {
    e.preventDefault();
    if (currentIndex > 0) fetchSchedule(currentIndex - 1);
  });

  nextBtn.addEventListener('click', function (e) {
    e.preventDefault();
    if (currentIndex < totalDays - 1) fetchSchedule(currentIndex + 1);
  });

  window.addEventListener('popstate', function (e) {
    if (e.state && e.state.day !== undefined) {
      fetchSchedule(e.state.day);
    }
  });

});
```

## OUTPUT:
![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)
## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
