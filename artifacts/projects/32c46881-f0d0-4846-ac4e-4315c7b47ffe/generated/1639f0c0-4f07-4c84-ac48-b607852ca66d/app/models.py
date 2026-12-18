from django.db import models
from django.core.exceptions import ValidationError


class Owner(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=80)
    telephone = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'owner'

    def __str__(self):
        return str(self.pk)


class PetType(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'pettype'

    def __str__(self):
        return str(self.pk)


class Pet(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.TextField()
    birth_date = models.DateField(null=True, blank=True)
    type = models.ForeignKey('PetType', on_delete=models.CASCADE, null=True, blank=True, db_column='type_id', related_name='pets')
    owner = models.ForeignKey('Owner', on_delete=models.CASCADE, null=True, blank=True, db_column='owner_id', related_name='pets')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'pet'

    def __str__(self):
        return str(self.pk)


class Visit(models.Model):
    id = models.BigAutoField(primary_key=True)
    date = models.DateField(null=True, blank=True)
    description = models.CharField(max_length=255)
    pet = models.ForeignKey('Pet', on_delete=models.CASCADE, null=True, blank=True, db_column='pet_id', related_name='visits')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'visit'

    def __str__(self):
        return str(self.pk)


class Specialty(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'specialty'

    def __str__(self):
        return str(self.pk)


class Vet(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    specialties = models.ManyToManyField('Specialty', blank=True, related_name='vets')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'vet'

    def __str__(self):
        return str(self.pk)


# Model class name compatibility aliases
owner = Owner
pet = Pet
pettype = PetType
Pettype = PetType
specialty = Specialty
vet = Vet
visit = Visit