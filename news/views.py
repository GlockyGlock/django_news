
from django.views.generic import ListView, DetailView
from .models import Article

class ArticleListView(ListView):
    model=Article
    template_name='news/index.html'
    context_object_name='articles'

    def get_queryset(self):
        qs=Article.objects.filter(is_published=True).order_by('-created_at')
        q=self.request.GET.get('q')
        if q: qs=qs.filter(title__icontains=q)
        return qs

class ArticleDetailView(DetailView):
    model=Article
    template_name='news/detail.html'
    context_object_name='article'
