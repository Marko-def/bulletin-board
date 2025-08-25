from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.contrib.auth.models import User

def send_newsletter(subject, message):
    users = User.objects.all()
    for user in users:
        send_mail(subject, message, 'from@example.com', [user.email])