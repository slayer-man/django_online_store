from django import forms
from catalog.models import Product

FORBIDDEN_WORDS = [
    'казино',
    'криптовалюта',
    'крипта',
    'биржа',
    'дешево',
    'бесплатно',
    'обман',
    'полиция',
    'радар',
]


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'


class ProductForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Product
        fields = ('name', 'description', 'image', 'category', 'price')

    def clean_name(self):
        name = self.cleaned_data.get('name', '')
        for word in FORBIDDEN_WORDS:
            if word in name.lower():
                raise forms.ValidationError(f'Название не может содержать запрещённое слово: «{word}».')
        return name

    def clean_description(self):
        description = self.cleaned_data.get('description') or ''
        for word in FORBIDDEN_WORDS:
            if word in description.lower():
                raise forms.ValidationError(f'Описание не может содержать запрещённое слово: «{word}».')
        return description

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Цена продукта не может быть отрицательной.')
        return price

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            max_size = 5 * 1024 * 1024  # 5 МБ
            if image.size > max_size:
                raise forms.ValidationError('Размер изображения не должен превышать 5 МБ.')

            allowed_types = ['image/jpeg', 'image/png']
            content_type = getattr(image, 'content_type', None)
            if content_type and content_type not in allowed_types:
                raise forms.ValidationError('Допустимы только изображения в формате JPEG или PNG.')
            elif not image.name.lower().endswith(('.jpg', '.jpeg', '.png')):
                raise forms.ValidationError('Допустимы только изображения в формате JPEG или PNG.')
        return image
