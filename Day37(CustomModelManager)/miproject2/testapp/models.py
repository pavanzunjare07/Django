from django.db import models

# Note: Based on our requirement, we can define our own new metods also inside CustomManager class.
class CustomManager(models.Manager):
    def get_queryset(self):
        qs = super().get_queryset().order_by('eno')
        return qs
    


class Employee(models.Model):
    eno = models.IntegerField()
    ename = models.CharField(max_length=30)
    esal = models.IntegerField()
    eaddr = models.CharField(max_length=40)

    objects = CustomManager()


# Proxy Model Inheritance 
class ProxyEmployee(Employee):
    class Meta:
        proxy = True
        ordering = ['-esal']  #Table is same but ordering is customized
        
