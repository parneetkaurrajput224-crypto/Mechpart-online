from django.db import models

class Part(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(max_length=100)
    quantity = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to="parts/", null=True, blank=True)

    def __str__(self):
        return self.name
    