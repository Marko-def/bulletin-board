from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

CATEGORY_CHOICES = [
    ('Tanks', 'Танки'),
    ('Healers', 'Хилы'),
    ('DPS', 'ДД'),
    ('Traders', 'Торговцы'),
    ('GuildMasters', 'Гилдмастеры'),
    ('QuestGivers', 'Квестгиверы'),
    ('Blacksmiths', 'Кузнецы'),
    ('Tanners', 'Кожевники'),
    ('Alchemists', 'Зельевары'),
    ('SpellMasters', 'Мастера заклинаний'),
]

class Announcement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

class Response(models.Model):
    announcement = models.ForeignKey(Announcement, related_name='responses', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

@receiver(post_save, sender=Response)
def send_response_notification(sender, instance, created, **kwargs):
    if created:
        send_mail(
            'Новый отклик на ваше объявление',
            f'Пользователь {instance.user.username} оставил отклик на ваше объявление.',
            'from@example.com',
            [instance.announcement.user.email],
        )