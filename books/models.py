from django.db import models
from pyexpat import model


# Create your models here.
# API RESPONSE
#    "cover_i": 258027,
#    "has_fulltext": true,
#    "edition_count": 120,
#    "title": "The Lord of the Rings",
#    "author_name": [
#        "J. R. R. Tolkien"
#    ],
#    "first_publish_year": 1954,
#    "key": "OL27448W",
#    "ia": [
#        "returnofking00tolk_1",
#        "lordofrings00tolk_1",
#        "lordofrings00tolk_0",
#    ],
#    "author_key": [
#        "OL26320A"
#    ],
#    "public_scan_b": true
#}

class Book(models.Model):
    title = model.textField()
    author = model.textField()
    isbn = model.textField()