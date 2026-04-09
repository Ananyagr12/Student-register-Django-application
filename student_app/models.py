from django.db import models

# fields represents the attributes of the model.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    phone_number = models.IntegerField(max_length=15)


    def __str__(self):
        return self.name # This method is used to return the string representation of the object. It is used in the admin panel to display the name of the object instead of the default representation.


# Create your models here.
