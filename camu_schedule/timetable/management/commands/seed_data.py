"""
Management command to populate the database with timetable data.
Run: python manage.py seed_data
"""
from datetime import date, time
from django.core.management.base import BaseCommand
from timetable.models import Subject, ClassSession


SUBJECTS = [
    ('19AI414', 'Fundamentals of Web Application Development'),
    ('19AI410', 'Introduction to Machine Learning'),
    ('19AI304', 'Fundamentals of C Programming'),
    ('6683',    'Mentor Meet (ECA-M)'),
    ('22HS102', 'தமிழரும் தொழில்நுட்பமும் / Tamils and Technology'),
]

SESSIONS = [
    # date(Y,M,D)       subject_code    start        end         teacher       room
    # ── 25 May 2026 ──
    (date(2026,5,25), '19AI414', time(8,0),  time(9,0),  'VIJAYAN P',   None),
    (date(2026,5,25), '19AI414', time(9,0),  time(10,0), 'VIJAYAN P',   None),
    (date(2026,5,25), '19AI410', time(13,0), time(14,0), 'SUHASINI S',  None),
    (date(2026,5,25), '19AI410', time(14,0), time(15,0), 'SUHASINI S',  None),
    (date(2026,5,25), '19AI304', time(15,0), time(16,0), 'Trainer 3',   None),
    (date(2026,5,25), '19AI304', time(16,0), time(17,0), 'Trainer 3',   None),
    # ── 26 May 2026 ──
    (date(2026,5,26), '19AI304', time(8,0),  time(9,0),  'Trainer 3',   None),
    (date(2026,5,26), '19AI304', time(9,0),  time(10,0), 'Trainer 3',   None),
    (date(2026,5,26), '19AI410', time(10,0), time(11,0), 'SUHASINI S',  None),
    (date(2026,5,26), '19AI410', time(11,0), time(12,0), 'SUHASINI S',  None),
    # ── 27 May 2026 ──
    (date(2026,5,27), '19AI410', time(8,0),  time(9,0),  'SUHASINI S',  None),
    (date(2026,5,27), '19AI410', time(9,0),  time(10,0), 'SUHASINI S',  None),
    (date(2026,5,27), '19AI304', time(10,0), time(11,0), 'Trainer 3',   None),
    (date(2026,5,27), '19AI304', time(11,0), time(12,0), 'Trainer 3',   None),
    (date(2026,5,27), '6683',    time(13,0), time(14,0), 'Pradeep R',   '6683'),
    (date(2026,5,27), '6683',    time(14,0), time(15,0), 'Pradeep R',   '6683'),
    # ── 28 May 2026 ──
    (date(2026,5,28), '19AI414', time(8,0),  time(9,0),  'VIJAYAN P',   None),
    (date(2026,5,28), '19AI414', time(9,0),  time(10,0), 'VIJAYAN P',   None),
    (date(2026,5,28), '19AI414', time(10,0), time(11,0), 'VIJAYAN P',   None),
    (date(2026,5,28), '19AI414', time(11,0), time(12,0), 'VIJAYAN P',   None),
    (date(2026,5,28), '19AI304', time(13,0), time(14,0), 'Trainer 3',   None),
    (date(2026,5,28), '19AI304', time(14,0), time(15,0), 'Trainer 3',   None),
    # ── 29 May 2026 ──
    (date(2026,5,29), '19AI414', time(8,0),  time(9,0),  'VIJAYAN P',   None),
    (date(2026,5,29), '19AI414', time(9,0),  time(10,0), 'VIJAYAN P',   None),
    (date(2026,5,29), '19AI410', time(10,0), time(11,0), 'SUHASINI S',  None),
    (date(2026,5,29), '19AI410', time(11,0), time(12,0), 'SUHASINI S',  None),
    (date(2026,5,29), '22HS102', time(18,26),time(18,27),'Manimaran G', None),
]


class Command(BaseCommand):
    help = 'Seed the database with Saveetha timetable data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Clearing old data...')
        ClassSession.objects.all().delete()
        Subject.objects.all().delete()

        self.stdout.write('Creating subjects...')
        subject_map = {}
        for code, name in SUBJECTS:
            s = Subject.objects.create(code=code, name=name)
            subject_map[code] = s
            self.stdout.write(f'  + {s}')

        self.stdout.write('Creating class sessions...')
        for row in SESSIONS:
            d, code, start, end, teacher, room = row
            ClassSession.objects.create(
                subject    = subject_map[code],
                date       = d,
                start_time = start,
                end_time   = end,
                teacher    = teacher,
                room       = room,
            )

        self.stdout.write(self.style.SUCCESS(
            f'\nDone!  {Subject.objects.count()} subjects, '
            f'{ClassSession.objects.count()} sessions created.'
        ))
