from datetime import time

from django.core.management.base import BaseCommand

from timetable.models import TimeSlot

SAMPLE_SLOTS = [
    ('Monday', time(9, 0), time(10, 0), 'Mathematics', 'Dr. A. Sharma', 'Room 101'),
    ('Monday', time(10, 0), time(11, 0), 'Physics', 'Prof. R. Iyer', 'Room 102'),
    ('Monday', time(11, 15), time(12, 15), 'Data Structures', 'Ms. K. Nair', 'Lab 1'),
    ('Tuesday', time(9, 0), time(10, 0), 'Web Development', 'Mr. S. Verma', 'Lab 2'),
    ('Tuesday', time(10, 0), time(11, 0), 'Discrete Mathematics', 'Dr. P. Rao', 'Room 201'),
    ('Tuesday', time(11, 15), time(12, 15), 'Operating Systems', 'Prof. M. Khan', 'Room 202'),
    ('Wednesday', time(9, 0), time(10, 0), 'Software Engineering', 'Ms. N. Gupta', 'Room 101'),
    ('Wednesday', time(10, 0), time(11, 0), 'Database Systems', 'Mr. V. Menon', 'Lab 3'),
    ('Wednesday', time(11, 15), time(12, 15), 'Computer Networks', 'Dr. T. Bose', 'Room 103'),
    ('Thursday', time(9, 0), time(10, 0), 'Python Programming', 'Ms. K. Nair', 'Lab 1'),
    ('Thursday', time(10, 0), time(11, 0), 'Artificial Intelligence', 'Prof. R. Iyer', 'Room 202'),
    ('Friday', time(9, 0), time(10, 0), 'Cloud Computing', 'Mr. S. Verma', 'Lab 2'),
    ('Friday', time(10, 0), time(11, 0), 'Project Work', 'Dr. A. Sharma', 'Seminar Hall'),
]


class Command(BaseCommand):
    help = 'Insert sample timetable records (skips existing identical records).'

    def handle(self, *args, **options):
        created = 0
        for day, start, end, subject, faculty, classroom in SAMPLE_SLOTS:
            _, was_created = TimeSlot.objects.get_or_create(
                day=day,
                start_time=start,
                end_time=end,
                subject_name=subject,
                defaults={'faculty_name': faculty, 'classroom': classroom},
            )
            created += was_created

        self.stdout.write(self.style.SUCCESS(
            f'{created} new record(s) added. Total records: {TimeSlot.objects.count()}'
        ))
