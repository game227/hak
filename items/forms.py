from django import forms

from .models import Item, ItemImage, ItemRequest, ExchangeRequest, Review


class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = [
            'title', 'description', 'category', 'subcategory',
            'condition', 'item_type', 'location', 'phone',
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Buyum nomi'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'subcategory': forms.Select(attrs={'class': 'form-select'}),
            'condition': forms.Select(attrs={'class': 'form-select'}),
            'item_type': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masalan: Yunusobod, Toshkent'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998 XX XXX XX XX'}),
        }


class ItemImageForm(forms.ModelForm):
    class Meta:
        model = ItemImage
        fields = ['image']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }


ItemImageFormSet = forms.inlineformset_factory(
    Item, ItemImage, form=ItemImageForm, extra=3, max_num=5, can_delete=True
)


class ItemSearchForm(forms.Form):
    q = forms.CharField(required=False, label='Qidiruv', widget=forms.TextInput(attrs={
        'class': 'form-control form-control-lg',
        'placeholder': 'Telefon, kitob, stol, noutbuk...',
    }))
    category = forms.CharField(required=False, widget=forms.HiddenInput())
    subcategory = forms.CharField(required=False, widget=forms.HiddenInput())
    condition = forms.CharField(required=False, widget=forms.HiddenInput())
    item_type = forms.CharField(required=False, widget=forms.HiddenInput())
    location = forms.CharField(required=False, widget=forms.HiddenInput())


class ItemRequestForm(forms.ModelForm):
    class Meta:
        model = ItemRequest
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Egaga xabar yozing (ixtiyoriy)',
            }),
        }


class ExchangeRequestForm(forms.ModelForm):
    class Meta:
        model = ExchangeRequest
        fields = ['offered_item', 'message']
        widgets = {
            'offered_item': forms.Select(attrs={'class': 'form-select'}),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Almashish taklifingiz haqida yozing',
            }),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
