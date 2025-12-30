from django.db import models

class Blog(models.Model):
    blog_tittle = models.CharField(max_length=200)
    blog_body = models.TextField()

    def __str__(self):
        return self.blog_tittle

class Comment(models.Model):
    blog = models.ForeignKey(Blog, related_name='comments', on_delete=models.CASCADE)
    comment_text = models.TextField()
    author = models.CharField(max_length=100)

    def __str__(self):
        return self.comment_text