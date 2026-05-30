from django.db import models


class Subject(models.Model):
    """Represents a subject / course."""
    code        = models.CharField(max_length=20, unique=True)
    name        = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} ({self.code})"


class ClassSession(models.Model):
    """A single class slot on a specific date."""
    subject     = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='sessions')
    date        = models.DateField()
    start_time  = models.TimeField()
    end_time    = models.TimeField()
    teacher     = models.CharField(max_length=100)
    room        = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        ordering = ['date', 'start_time']

    def __str__(self):
        return f"{self.subject.name} | {self.date} {self.start_time}"

    @property
    def duration_minutes(self):
        from datetime import datetime, date
        start = datetime.combine(date.today(), self.start_time)
        end   = datetime.combine(date.today(), self.end_time)
        return int((end - start).seconds / 60)

    @property
    def time_display(self):
        def fmt(t):
            h = t.hour
            m = t.minute
            period = 'AM' if h < 12 else 'PM'
            h12 = h % 12 or 12
            return f"{h12}:{m:02d} {period}"
        return f"{fmt(self.start_time)} – {fmt(self.end_time)} ({self.duration_minutes} min)"
