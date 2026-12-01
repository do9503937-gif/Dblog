from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic.edit import CreateView,UpdateView
# from django.views.generic.detail import DetailView
from django.views.generic import TemplateView,ListView, DeleteView
from .models import Post,Categories
from .forms import PostForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.utils.decorators import method_decorator
from django.views.decorators.vary import vary_on_headers
from django.http import HttpResponseRedirect
from django.db.models import Q
from django.shortcuts import get_object_or_404




# Create your views here.

# def test(request):
#     return render(request,'blog/post_detail.html')

#create post
class CreatePost(LoginRequiredMixin,CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['category'].queryset = Categories.objects.all()
        return form

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

#post details
# class PostDetail(DetailView):
#     model = Post
#     template_name = 'blog/post_detail.html'
#     context_object_name = 'post'
class PostDetail(TemplateView):
    template_name = "blog/post_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = get_object_or_404(Post, pk=self.kwargs["pk"])
        context["post"] = post
        context["posts"] = Post.objects.exclude(pk=post.pk).order_by("-created_at")[:4]
        return context
#post list
@method_decorator(vary_on_headers("HX-Request"), name="dispatch")  # stop caches mixing partial/full pages
class PostListView(ListView):          # the view behind blog.html
    model = Post
    paginate_by = 4                    # gives templates `page_obj`; `posts` is the current page
    context_object_name = "posts"

    def get_queryset(self):
        qs = super().get_queryset().select_related("category").order_by("-created_at")
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q))
        return qs

    def get_template_names(self):
        if self.request.htmx and not self.request.htmx.boosted and not self.request.htmx.history_restore_request:
            return ["blog/_post_results.html"]
        return ["blog/blog.html"]

#edit post
class EditPost(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"

    def test_func(self):
        return self.get_object().user == self.request.user


    
#delete post
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = reverse_lazy("blog:posts")
    template_name = "blog/post_delete.html"     # non-JS fallback

    def test_func(self):
        return self.get_object().user == self.request.user

    def form_valid(self, form):
        self.object.delete()
        if self.request.htmx and not self.request.htmx.boosted:
            # Empty main body -> HTMX removes the card. The OOB <p> updates the "N stories" counter.
            total = Post.objects.filter(user=self.request.user).count()
            return render(self.request, "accounts/_post_total.html", {"total": total, "oob": True})
        return HttpResponseRedirect(self.get_success_url())
