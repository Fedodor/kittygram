from rest_framework.test import APITestCase

from .models import Cat


class CatTests(APITestCase):
    def test_create_and_list(self):
        data = {'name': 'Мята', 'color': 'серый', 'birth_year': 2020}
        self.assertEqual(self.client.post('/cats/', data, format='json').status_code, 201)
        self.assertEqual(self.client.get('/cats/').json(), [{'id': Cat.objects.get().pk, **data}])

    def test_missing_color(self):
        response = self.client.post('/cats/', {'name': 'Мята'}, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('color', response.json())
        self.assertFalse(Cat.objects.exists())
