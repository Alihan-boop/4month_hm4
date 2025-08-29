from django.shortcuts import render, redirect
from django.views.generic import CreateView, UpdateView, ListView
from django.urls import reverse_lazy
from .forms import ContactForm, PostForm
from .models import Post
def contact_view(request):
    name = ''
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
    else:
        form = ContactForm()
    return render(request, 'blog/contact.html', {'form': form, 'name': name})
class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    success_url = reverse_lazy('post_list')
class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    success_url = reverse_lazy('post_list')
