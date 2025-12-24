from django.contrib import admin
from .models import Chairman,AJK, Ahli, Tanggungan, Kematian, Chairman, Payment

# Register your models here.
admin.site.register(AJK)
admin.site.register(Ahli)
admin.site.register(Tanggungan)
admin.site.register(Payment)
admin.site.register(Kematian)
admin.site.register(Chairman)

