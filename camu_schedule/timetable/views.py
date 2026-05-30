from datetime import date, timedelta
from django.shortcuts import render
from django.http import JsonResponse
from .models import ClassSession


# Available schedule dates (from the timetable screenshots)
SCHEDULE_DATES = [
    date(2026, 5, 25),
    date(2026, 5, 26),
    date(2026, 5, 27),
    date(2026, 5, 28),
    date(2026, 5, 29),
]


def timetable_view(request):
    """Main timetable page — shows day-by-day schedule."""
    # Read date index from query param, default 0 (first date)
    try:
        idx = int(request.GET.get('day', 0))
    except (ValueError, TypeError):
        idx = 0

    idx = max(0, min(idx, len(SCHEDULE_DATES) - 1))

    current_date = SCHEDULE_DATES[idx]

    sessions = ClassSession.objects.filter(date=current_date).select_related('subject')

    context = {
        'sessions'       : sessions,
        'current_date'   : current_date,
        'current_index'  : idx,
        'total_days'     : len(SCHEDULE_DATES),
        'has_prev'       : idx > 0,
        'has_next'       : idx < len(SCHEDULE_DATES) - 1,
        'prev_index'     : idx - 1,
        'next_index'     : idx + 1,
        'all_dates'      : SCHEDULE_DATES,
        'student_name'   : 'KARTHIKEYAN A',
        'college_name'   : 'Saveetha Engineering College (Autonomous)',
        'semester'       : 'EVEN-JUNIOR | 2025-2026',
    }
    return render(request, 'timetable/index.html', context)


def schedule_api(request):
    """API endpoint — returns JSON for a given date index."""
    try:
        idx = int(request.GET.get('day', 0))
    except (ValueError, TypeError):
        idx = 0

    idx = max(0, min(idx, len(SCHEDULE_DATES) - 1))
    current_date = SCHEDULE_DATES[idx]

    sessions = ClassSession.objects.filter(date=current_date).select_related('subject')

    data = {
        'date'      : current_date.strftime('%d %B %Y'),
        'has_prev'  : idx > 0,
        'has_next'  : idx < len(SCHEDULE_DATES) - 1,
        'sessions'  : [
            {
                'name'   : s.subject.name,
                'code'   : s.subject.code,
                'time'   : s.time_display,
                'teacher': s.teacher,
                'room'   : s.room or '',
            }
            for s in sessions
        ],
    }
    return JsonResponse(data)
