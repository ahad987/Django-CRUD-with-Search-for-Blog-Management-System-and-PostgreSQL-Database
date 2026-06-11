from django.db import models

class BlogModel(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    author_name = models.CharField(max_length=100, null=True, blank=True)
    content = models.TextField(null=True, blank=True)

    ctg = [
        ('Educational','Educational'),
        ('Technologies','Technologies'),
        ('Sports','Sports'),

    ]

    category = models.CharField(choices=ctg, max_length=100, null=True, blank=True)
    blog_image = models.ImageField(upload_to='media/blog_img', null=True, blank=True)
    publish_date = models.DateField(null=True, blank=True)
    create_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
    