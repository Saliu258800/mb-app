from django.test import TestCase
from django.urls import reverse
from .models import Post

# Create your tests here.
class PostModelTest(TestCase):
    
    def setUp(self):
        Post.objects.create(text='Testing models')

    def test_text_content(self):
        post = Post.objects.get(id=1)
        expected_object_name = f'{post.text}'
        self.assertEqual(expected_object_name, 'Testing models')

class HomepageTest(TestCase):
    
    def setUp(self):
        Post.objects.create(text='Retesting models')

    def test_view_url(self):
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)

    def test_view_url_by_name(self):
        res = self.client.get(reverse('home'))
        self.assertEqual(res.status_code, 200)
    
    def test_view_template(self):
         res = self.client.get(reverse('home'))
         self.assertEqual(res.status_code, 200)
         self.assertTemplateUsed(res, 'home.html')
         
