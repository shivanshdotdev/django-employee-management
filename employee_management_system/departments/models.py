from typing import override

from django.db import models

class Department(models.Model):
    dept_id = models.IntegerField(primary_key= True)
    name = models.CharField(max_length = 100)
    location = models.CharField(max_length = 20)
    
    

    @override
    def __str__(self):
        return (f"{self.name}, with ID {self.dept_id}")
