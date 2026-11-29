from django.contrib import admin
from .models import Entrenador, EspeciePokemon, PokemonCapturado

# Register your models here.
admin.site.register([])

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):
    
    list_display = ('id', 'nombre', 'region')
    list_filter = ("region",)
    search_fields = ("nombre", "region")
    fields = ("region", "nombre")
    ordering = ("nombre",)
    list_per_page = 4
    readonly_fields = ("id",)

@admin.register(EspeciePokemon)
class EspeciePokemonAdmin(admin.ModelAdmin):
    list_display = ("id", "numero_pokedex", "nombre")
    search_fields = ("nombre",)
    ordering = ("numero_pokedex",)

@admin.register(PokemonCapturado)
class PokemonCapturadoAdmin(admin.ModelAdmin):
    list_display = ("id", "especie", "entrenador", "apodo", "nivel")
    list_filter = ("entrenador__region", "especie")
    search_fields = ("apodo", "especie__nombre", "entrenador__nombre")
    list_select_related = ("entrenador", "especie")