from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.management.base import BaseCommand
from blog.models import Blog
from catalog.models import Product

class Command(BaseCommand):
    help = 'Создает группы "Модератор продуктов" и "Контент-менеджер" и назначает им права'

    def handle(self, *args, **options):
        # 1. Группа "Модератор продуктов"
        mod_group, _ = Group.objects.get_or_create(name='Модератор продуктов')
        product_ct = ContentType.objects.get_for_model(Product)
        can_unpublish = Permission.objects.get(codename='can_unpublish_product', content_type=product_ct)
        can_delete_product = Permission.objects.get(codename='delete_product', content_type=product_ct)
        mod_group.permissions.set([can_unpublish, can_delete_product])
        self.stdout.write(self.style.SUCCESS('Группа "Модератор продуктов" настроена!'))

        # 2. Группа "Контент-менеджер" (Дополнительное задание)
        cm_group, _ = Group.objects.get_or_create(name='Контент-менеджер')
        blog_ct = ContentType.objects.get_for_model(Blog)
        blog_permissions = Permission.objects.filter(content_type=blog_ct)
        cm_group.permissions.set(blog_permissions)
        self.stdout.write(self.style.SUCCESS('Группа "Контент-менеджер" настроена!'))
