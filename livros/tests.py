from datetime import date

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Livro


class LivroApiTests(APITestCase):
    def setUp(self):
        self.payload = {
            'titulo': 'Livro de teste',
            'autor': 'Autora de teste',
            'genero': 'FICCAO',
            'ano_publicacao': 2020,
        }

    def test_create_and_list_books(self):
        response = self.client.post(reverse('livro-list'), self.payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Livro.objects.count(), 1)

        response = self.client.get(reverse('livro-list'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_partial_update_and_delete_book(self):
        livro = Livro.objects.create(**self.payload)
        detail_url = reverse('livro-detail', args=[livro.pk])

        response = self.client.patch(detail_url, {'titulo': 'Título atualizado'}, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['titulo'], 'Título atualizado')
        self.assertEqual(response.data['autor'], self.payload['autor'])

        response = self.client.delete(detail_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Livro.objects.filter(pk=livro.pk).exists())

    def test_rejects_publication_year_after_current_year(self):
        payload = {**self.payload, 'ano_publicacao': date.today().year + 1}

        response = self.client.post(reverse('livro-list'), payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('ano_publicacao', response.data)
