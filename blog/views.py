from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.mail import send_mail
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from blog.models import Blog


class BlogListView(ListView):
    model = Blog
    template_name = 'blog/blog_list.html'
    context_object_name = 'blogs'

    def get_queryset(self):
        return super().get_queryset().filter(is_published=True)


class BlogDetailView(DetailView):
    model = Blog
    template_name = 'blog/blog_detail.html'
    context_object_name = 'blog'

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        self.object.views_count += 1
        self.object.save(update_fields=['views_count'])

        if self.object.views_count == 100:
            send_mail(
                subject='Поздравляем! Статья набрала 100 просмотров!',
                message=f'Ваша статья «{self.object.title}» достигла отметки в 100 просмотров.',
                from_email=settings.DEFAULT_FROM_EMAIL or 'noreply@skystore.ru',
                recipient_list=[settings.DEFAULT_FROM_EMAIL or 'admin@skystore.ru'],
                fail_silently=True,
            )

        return self.object


class BlogCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Blog
    fields = ('title', 'content', 'preview', 'is_published')
    template_name = 'blog/blog_form.html'
    success_url = reverse_lazy('blog:blog_list')
    permission_required = 'blog.add_blog'

class BlogUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Blog
    fields = ('title', 'content', 'preview', 'is_published')
    template_name = 'blog/blog_form.html'
    permission_required = 'blog.change_blog'

    def get_success_url(self):
        return reverse('blog:blog_detail', kwargs={'pk': self.object.pk})

class BlogDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Blog
    template_name = 'blog/blog_confirm_delete.html'
    success_url = reverse_lazy('blog:blog_list')
    permission_required = 'blog.delete_blog'
