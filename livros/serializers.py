from datetime import date

from rest_framework import serializers

from .models import Livro


class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = ['id', 'titulo', 'autor', 'genero', 'ano_publicacao']

    def validate_ano_publicacao(self, value):
        if value < 1450 or value > date.today().year:
            raise serializers.ValidationError('Ano de publicação inválido.')
        return value
