from django.db import models

class Status(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self): return self.name

class Type(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self): return self.name

class Category(models.Model):
    name = models.CharField(max_length=50)
    type = models.ForeignKey(Type, on_delete=models.CASCADE, related_name='categories')
    def __str__(self): return self.name

class SubCategory(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    def __str__(self): return self.name

class DDSRecord(models.Model):
    created_at = models.DateField(auto_now_add=True)
    custom_date = models.DateField()
    status = models.ForeignKey(Status, on_delete=models.PROTECT)
    type = models.ForeignKey(Type, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    comment = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.category.type_id != self.type_id:
            raise ValueError("Category must belong to the selected Type.")
        if self.subcategory.category_id != self.category_id:
            raise ValueError("SubCategory must belong to the selected Category.")
        super().save(*args, **kwargs)

