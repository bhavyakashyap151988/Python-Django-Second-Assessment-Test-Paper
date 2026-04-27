from django.db import models

# ---------------------------------------------------
# Student Model
# This class represents a table in the database
# ---------------------------------------------------
class Student(models.Model):
    name = models.CharField(max_length=100)   # Student Name
    email = models.EmailField(unique=True)    # Email (unique)
    course = models.CharField(max_length=100) # Course Name
    marks = models.IntegerField()             # Marks

    # -----------------------------------------------
    # This function defines how data will be shown
    # in admin panel / shell
    # -----------------------------------------------
    def __str__(self):
        return self.name
