/* ══════════════════════════════════════
   CAMU Schedule - script.js
   AJAX navigation for Django backend
   ══════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', function () {

  /* current day index is injected by Django template into window.CURRENT_INDEX */
  var currentIndex = window.CURRENT_INDEX || 0;
  var totalDays    = window.TOTAL_DAYS    || 5;

  function fetchSchedule(idx) {
    fetch('/api/schedule/?day=' + idx)
      .then(function (res) { return res.json(); })
      .then(function (data) {
        currentIndex = idx;

        /* Update date label */
        document.getElementById('dateLabel').textContent = data.date;

        /* Update nav links */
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

        /* Update schedule container */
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

        /* Update browser URL without page reload */
        window.history.pushState({day: idx}, '', '/?day=' + idx);
      })
      .catch(function (err) {
        console.error('Schedule fetch error:', err);
      });
  }

  /* Wire up initial buttons */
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

  /* Handle browser back/forward */
  window.addEventListener('popstate', function (e) {
    if (e.state && e.state.day !== undefined) {
      fetchSchedule(e.state.day);
    }
  });

});
