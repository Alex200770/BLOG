from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=50)
    content = models.TextField()
    publish_date = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f'{self.author} - {self.title}'