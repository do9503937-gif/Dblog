from django.shortcuts import render
from django.views.generic import TemplateView
from blog.models import Post

# Create your views here.

def about(request):
    return render(request,'core/about.html')

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['featured_post'] = Post.objects.filter(
            is_featured=True
        ).first()

        context['posts'] = Post.objects.order_by('-created_at')[:3]

        return context


        

# class HomeView(TemplateView):
#     template_name = 'core/home.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)

#         context['test_message'] = 'HOME VIEW IS WORKING'

#         context['featured_post'] = Post.objects.filter(
#             is_featured=True
#         ).first()

#         print("HOME VIEW EXECUTED")
#         print("TOTAL POSTS:", Post.objects.count())
#         print("FEATURED POSTS:", Post.objects.filter(is_featured=True).count())
#         print("FEATURED OBJECT:", context['featured_post'])

#         return context