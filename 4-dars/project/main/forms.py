from datetime import datetime

from django import forms
from django.core.exceptions import ValidationError

from .models import Category, News, Comment


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        exclude = ['views']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Sarlovhasi',
                'class': 'form-control',
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'published_year': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'published': forms.CheckboxInput(attrs={
                'class': 'form-checkbox'
            }),
        }
        labels = {
            'title': 'Nomi',
            'text': 'Matni',
            'published_year': 'Yili',
            'image': 'Rasmi',
            'category': 'Kategoriyasi',
            'published': 'Saytga chiqarish'
        }

    def clean_published_year(self):
        published_year = self.cleaned_data.get('published_year')
        current_year = datetime.now().year
        if published_year > current_year:
            raise ValidationError('Kelajakda bunday kitob hali yoq')
        return published_year

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control ',
                'rows': 2,
                'id': 'myTextarea'
            })
        }