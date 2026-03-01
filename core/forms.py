from django import forms
from .models import Product

# Валидация - проверка на правильность полей
# Кастомные валидаторы
# def clean_название_поля(self):

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "price", "description"]

        labels = {
            "name": "Название товара",
            "price": "Цена",
            "description": "Описание",
        }

        help_texts = {
            "name": "Введите название товара"
        }
    
    def clean_name(self):
        name = self.cleaned_data.get("name")

        if "шалава" in name.lower():
            raise forms.ValidationError("Ошибка: Тебе сказали не представляться, а ввести название товара")
        
        return name
    
    def clean_price(self):
        price = self.cleaned_data.get("price")

        if price < 5 or price > 1000000:
            raise forms.ValidationError("Ошибка: Тебе сказали ввести цену, а не свой вес")
        
        return price
    
    def clean_description(self):
        description = self.cleaned_data.get("description")

        if len(description) < 1 or len(description) > 500:
            raise forms.ValidationError("Ошибка: Тебе сказали описать товар, а не свою жирную мамашу")
        
        return description