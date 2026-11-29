from django.contrib import admin
from .models import Entrenador, EspeciePokemon, PokemonCapturado

# Register your models here.
admin.site.register([])

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'region')

@admin.register(EspeciePokemon)
class EspeciePokemonAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','numero_pokedex','tipo')

@admin.register(PokemonCapturado)
class PokemonCapturadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'apodo' , 'nivel', 'entrenador_id', 'especie_id')