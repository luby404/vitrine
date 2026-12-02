import uuid
from django.db import models

class BaseModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    id      = models.UUIDField(default=uuid.uuid4, primary_key=True, unique=True, editable=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True


