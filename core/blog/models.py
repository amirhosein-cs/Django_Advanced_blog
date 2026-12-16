from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
# Create your models here.

# getting user model object
User = get_user_model()

class Post(models.Model):
    '''
    this is a class to define posts for blog app
    '''
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(null=True, blank=True)
    title = models.CharField(max_length=250)
    content = models.TextField()
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True)
    status = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField()

    def __str__(self):
        return self.title
    def get_snippet(self):
        """
        Returns the first five characters of the post content.
        """
        return self.content[:5]
    def get_relative_url(self):
        """
        Returns the relative API URL of the current post.
        """
        return reverse("blog:api-v1:post-detail", kwargs={"pk": self.pk})
    def get_absolute_api_url(self):
        """
        Returns the absolute API URL route for the current post.
        """
        return reverse("blog:api-v1:post-detail", kwargs={"pk": self.pk})



class Category(models.Model):
    name = models.CharField(max_length=250)

    def __str__(self):
        return self.name
