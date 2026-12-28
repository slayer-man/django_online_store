# Интернет-магазин на Django (Skystore)

Веб-проект интернет-магазина с блогом, системой аутентификации, ролевой моделью прав доступа и кэшированием на базе Redis. Разработан на Django с использованием CBV и Bootstrap 5.

## Реализованная функциональность

### Кэширование и сервисы (ДЗ 29)
* **Брокер Redis:** настроено подключение к Redis (`django.core.cache.backends.redis.RedisCache`) с управлением через переменные окружения `CACHE_ENABLED` и `REDIS_URL`.
* **Кэширование страницы товара:** детальная карточка продукта (`/products/<int:pk>/`) кэшируется на 15 минут с помощью декоратора `cache_page`.
* **Низкоуровневое кэширование и сервисный слой (`catalog/services.py`):**
  * `get_products_from_cache()` — кэширует общий список продуктов по ключу `products_list` (TTL 15 минут).
  * `get_products_by_category(category_id)` — возвращает товары выбранной категории (`/category/<int:pk>/`) и кэширует их по ключу `category_{id}` (TTL 15 минут).

### Роли и права доступа (ДЗ 28)
* **Публикация и владелец (`owner`):** в модель `Product` добавлены поля `is_published` (по умолчанию `False`) и `owner` (заполняется автоматически при создании). Редактировать товар может только владелец, а удалять — владелец или модератор.
* **Группы и команда `create_groups`:** создаёт группы **«Модератор продуктов»** (`can_unpublish_product`, `delete_product`) и **«Контент-менеджер»** (права на управление блогом).

### Пользователи, каталог и блог
* **Кастомный `User` (`users`):** авторизация по `email` (`USERNAME_FIELD = 'email'`), поля `avatar`, `phone_number`, `country`, регистрация с отправкой приветственного письма и редактирование профиля (`/users/profile/`).
* **Каталог (`catalog`):** полный CRUD на CBV, закрытие управления товарами через `LoginRequiredMixin`, валидация запрещённых слов, цены и изображений, команда `add_products` для загрузки фикстур.
* **Блог (`blog`):** CRUD публикаций с фильтрацией по `is_published=True` и отправкой письма при достижении 100 просмотров.

## Стек технологий
* Python 3.15, Django 6.1, PostgreSQL, Redis, Pillow, Bootstrap 5, Poetry.

## Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com
   cd django_online_store
   ```

2. **Установите зависимости:**
   ```bash
   poetry install
   ```

3. **Создайте файл `.env`** на основе `.env.example` и укажите настройки БД и Redis:
   ```env
   SECRET_KEY=ваш_секретный_ключ
   DEBUG=True

   DB_NAME=online_store
   DB_USER=postgres
   DB_PASSWORD=ваш_пароль
   DB_HOST=localhost
   DB_PORT=5432

   CACHE_ENABLED=True
   REDIS_URL=redis://127.0.0.1:6379/1
   ```

4. **Убедитесь, что сервер Redis запущен** на порту `6379`.

5. **Примените миграции, создайте группы и загрузите тестовые товары:**
   ```bash
   poetry run python manage.py migrate
   poetry run python manage.py create_groups
   poetry run python manage.py add_products
   poetry run python manage.py createsuperuser
   ```

6. **Запустите сервер разработки:**
   ```bash
   poetry run python manage.py runserver
   ```
