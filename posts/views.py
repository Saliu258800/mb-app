from django.shortcuts import render
from django.views.generic import ListView
from .models import Post

# Create your views here.
class Homepage(ListView):
    model = Post
    template_name = 'home.html'
    context_object_name = 'posts_list'
