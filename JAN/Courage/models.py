from django.db import models


class User(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    school_attending = models.CharField(max_length=200)
    shirt_size = models.CharField(max_length=10)

    confirm_email = models.EmailField(blank=True, null=True)

    email = models.EmailField()
    grade_level = models.IntegerField()
    skill_level = models.IntegerField()

    guardians_number = models.CharField(max_length=2)
    guardians_name = models.CharField(max_length=14)
    def __str__(self):
        return self.first_name