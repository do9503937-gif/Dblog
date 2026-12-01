from django.shortcuts import render,get_object_or_404,redirect
from django.views.generic.edit import CreateView
from django.contrib.auth.models import User
from .forms import RegisterForm,EditUserForm,UpdateProfile
from django.contrib.auth.views import LoginView,LogoutView
from django.urls import reverse_lazy
from django.views.generic import TemplateView,View
from django.views.generic.edit import UpdateView
from .models import Profile
from blog.models import Post
from django.db import transaction
from django.core.paginator import Paginator


# Create your views here.

# def profile(request):
#     return render(request,'accounts/profile.html')

class ProfileView(TemplateView):
    template_name = "accounts/profile.html"
    htmx_template_name = "accounts/_profile_posts.html"

    def get_template_names(self):
        htmx = getattr(self.request, "htmx", None)
        if htmx and not htmx.boosted and not htmx.history_restore_request:
            return [self.htmx_template_name]
        return [self.template_name]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = get_object_or_404(Profile, pk=self.kwargs["pk"])
        posts = (
            Post.objects.filter(user=profile.user)
            .select_related("category")
            .order_by("-created_at")
        )
        page_obj = Paginator(posts, 2).get_page(self.request.GET.get("page"))

        context.update({
            "profile": profile,
            "user_post": page_obj,          # current page, looped in the template
            "page_obj": page_obj,           # used by includes/pagination.html
            "total": page_obj.paginator.count,
        })
        return context

    
class MyPost(TemplateView):
    template_name = 'accounts/my_posts.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['profile'] = get_object_or_404(
            Profile,
            pk = self.kwargs['pk']
        )

        user_posts = Profile.objects.get(pk = self.kwargs['pk'])

        context['total'] = Post.objects.filter(user_id = user_posts.user_id).count()

        context['user_post'] = Post.objects.filter(user_id = user_posts.user_id)

        return context

class Update(View):
    
    def get(self, request):
        user_form = EditUserForm(instance=request.user)

        profile_form = UpdateProfile(
            instance=request.user.profile
        )

        context = {
            'user_form': user_form,
            'profile_form': profile_form
        }

        return render(request, 'accounts/edit_profile.html', context)

    def post(self,request):
        user_form = EditUserForm(request.POST,instance = request.user)
        profile_form = UpdateProfile(request.POST,
                                     request.FILES,
                                     instance = request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            with transaction.atomic():
                user_form.save()
                profile_form.save()

            return redirect('account:profile')
        
        context = {
            'user_form' : user_form,
            'profile_form' : profile_form
        }

        return render(request,'accounts/edit_profile.html',context)
    
    

class Registration(CreateView):
    model = User
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy("account:login")

class Signin(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

class Signout(LogoutView):
    pass