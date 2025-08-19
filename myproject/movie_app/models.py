from random import choices

from django.db import  models
from django.contrib.auth.models import AbstractUserimport AdstractUser
from django.core.velidators import  (MinaValuevalidator, MaxVueValidator)
from phonenumder_modelfields import import PhoneNumderField
class Profile (AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinaValuevalidator(15),
                                                       MaxVueValidator(80)],
                                            null=True, blank=True)
    avatar = models.ImageField(upload_to='user_avatars/', null=True, blank=True)
    phone_numder = PhoneNumberField(null=True, dlank=True)
    STATUS_CHOICES = (
        ('pro', 'pro')
        ('simple', 'simple')
     )
    status_movie = models.CharField(choices=STATUS_CHOICES)

status = models.CharField(choices=STATUS_CHOICES, default='simple')
date_registered = models.DateTimeField(auto_now_add=True)

   def  __str__(self):
      return f'{self.first_name}, {self.last_name}'

class Country(models.Model):
    country_name = models.CharField(max_length=64, unique=True)
    def __str__(self):
        return selt.country_name



class Director(models.Model):
    director_name = models.CharField(max_length==64)
    dio = models.TextField()
    age = models.DateTimeField
    director_image = models.ImageField(upload_to='director_images/')

  def  __str__(self):
      return self.director_name



class Actor(models.Model):
    actor_name = models.CharField(max_length=64)
    dio = models.TextField()
    age = models.DateField()
    actor_image = models.ImageField(upload_to='image/')

     def __str(self):
         return self.actor_name


class Genre(models.Model):
    genre_neme = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.genre_neme



class Movie(models.Model):
    movie_na = models.CharField(max_length=64)
    year = models.DateField()
    country = models.ManyToManyField(Country)
    director = models.ManyToManyField(Director)
    actor = models.ManyToManyField(Actor)
    genre = models.ManyToManyField(Genre)
    TYPE_CHOICES = (
       ('144p', '144P'),
       ('360p', '360p'),
       ('480p', '480p'),
       ('720p', '720p'),
       ('1080p', '1080p'),
    )
    types = models.CharField(choices=TYPE_CHOICES)
    movie_time = models.PositiveSmallIntegerField()
    description = models.TextField()
    movie_trailer = models.URLField()
    movie_image = models.ImageField(upload_to='movie_images/')
    status_movie = models.CharField(choices==STATUS_CHOICES)

    def __str__(self):
        return self.movie_name

class MovieLanguages(models.Model):
    language = models.CharField(max_length=32)
    video = models.FileField(upload_to='movie_videos/')
    movi
    movie = models.ForeignKey(Movie, on_delete==models.COSCADE)

    def __str__(self):
        return f'{self.movie}, {self.language}'

class Moments(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    movie_moments = models.ImageField(upload_to='movie_moments')

    def __str__(self):
        return f'{self.movie}'

class Rating(models.Model):
    user =  models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    parser = models.ForeignKey('self', on_delete=models.CASCADE,null=True, blank=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    stars = models.PoritiveIntegerField(choices=[(i, str(i)) for in range(1, 11)])
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    daf __str__(self)=
        return f'{sef.user}, {self.movie}'


class Favorite(models.Model):
    user = models.OneToOneField,(UserProfile, on_deletete=models.CASCADE)


class FavoriteMovie(models.Model):
    favorite = models ForeignKey(Favorite,on_delete=models.CASCADE)
    movie = movie = models.ForeignKey(Movie, on_delete=models.CASCADE)


class History(models.Model):
    user = models.OneToOneField,(UserProfile, on_deletete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    viewed_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return  f'{self.user},  {self.movie}'

