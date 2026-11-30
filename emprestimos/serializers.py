from rest_framework import serializers

from .models import Emprestimo


class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source='leitor.nome', read_only=True)
    livro_titulo = serializers.CharField(source='livro.titulo', read_only=True)

    class Meta:
        model = Emprestimo
        fields = [
            'id',
            'data_emprestimo',
            'data_devolucao',
            'status',
            'leitor',
            'leitor_nome',
            'livro',
            'livro_titulo',
        ]

    def validate(self, data):
        data_emprestimo = data.get('data_emprestimo')
        data_devolucao = data.get('data_devolucao')
        if self.instance:
            if data_emprestimo is None:
                data_emprestimo = self.instance.data_emprestimo
            if data_devolucao is None:
                data_devolucao = self.instance.data_devolucao
        if data_emprestimo and data_devolucao and data_devolucao <= data_emprestimo:
            raise serializers.ValidationError(
                {'data_devolucao': 'A data de devolução precisa ser depois da data do empréstimo.'}
            )
        return data
