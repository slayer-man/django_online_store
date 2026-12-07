from django.core.management import call_command
from django.core.management.base import BaseCommand
from catalog.models import Category, Product


class Command(BaseCommand):
    help = 'Удаляет старые данные и загружает тестовые категории и продукты из фикстур'

    def handle(self, *args, **options):
        # 1. Предварительно удаляем продукты, затем категории (чтобы не нарушить ForeignKey)
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(self.style.WARNING('Существующие категории и продукты удалены из БД.'))

        # 2. Загружаем данные из существующих фикстур (сначала категории, затем продукты)
        call_command('loaddata', 'catalog/fixtures/categories.json')
        call_command('loaddata', 'catalog/fixtures/products.json')

        self.stdout.write(self.style.SUCCESS('Тестовые категории и продукты успешно загружены из фикстур!'))
