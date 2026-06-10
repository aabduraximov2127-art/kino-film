from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.text import slugify
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.urls import reverse
import uuid

# Create your models here.
class CustomUser(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150)
    avatar = models.ImageField(upload_to="avatars/", blank=True)
    bio = models.TextField(blank=True)
    slug = models.SlugField(unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
 
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    def __str__(self):
        return self.email
    
class Director(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="director_profile"
    )
    country = models.CharField(max_length=100)
    birth_year = models.IntegerField()
    photo = models.ImageField(upload_to="directors/", blank=True)
    awards = models.TextField(blank=True)
 
    def __str__(self):
        return self.user.full_name




class Post(models.Model):
    title=models.CharField(max_length=200,default='Title Kiriting')
    content=models.TextField(default='Content Kiriting')
    rasm=models.ImageField(upload_to='media/post_images/', blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    slug=models.SlugField(unique=True, blank=True, null=True)
    
    class Meta:
        ordering=['-created_at']
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) + '-' + str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})
    
    def __str__(self):
        return self.title
    
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
 
    def __str__(self):
        return self.name
    
    
class Movie(models.Model):
    director = models.ForeignKey('Director',on_delete=models.CASCADE,related_name="movies" )
    genres = models.ManyToManyField(Genre,related_name="movies",blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    poster = models.ImageField(upload_to="posters/", blank=True)
    release_year = models.IntegerField()
    rating = models.FloatField(default=0.0)
    slug = models.SlugField(unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
 
    class Meta:
        ordering = ["-release_year"]
        
        
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) + '-' + str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('movie_detail', kwargs={'slug': self.slug})
    
    def __str__(self):
        return self.title
    
class UserProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="profile")
    bio = models.TextField(blank=True)
    website = models.URLField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return self.user.full_name
    
@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    
@receiver(post_save, sender=CustomUser)
def save_profile(sender, instance, **kwargs):
    instance.profile.save()
    