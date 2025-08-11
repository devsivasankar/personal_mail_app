from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField


class Mail_Model(models.Model):
    from_address = models.EmailField()
    to_address = models.EmailField()
    subject = models.CharField(max_length=100)
    content = RichTextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.from_address} - {self.to_address}"
