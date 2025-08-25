from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Отправка новостной рассылки всем пользователям'

    def add_arguments(self, parser):
        parser.add_argument('subject', type=str)
        parser.add_argument('message', type=str)

    def handle(self, *args, **kwargs):
        subject = kwargs['subject']
        message = kwargs['message']
        users = User.objects.all()
        for user in users:
            send_mail(subject, message, 'from@example.com', [user.email])
        self.stdout.write(self.style.SUCCESS('Рассылка завершена!'))