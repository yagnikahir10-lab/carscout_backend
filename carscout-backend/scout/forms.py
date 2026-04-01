from django import forms
from django.forms import inlineformset_factory
from .models import Car, CarImage


# ================================
# CAR FORM
# ================================

class CarForm(forms.ModelForm):

    class Meta:
        model = Car
        fields = '__all__'
        exclude = ['seller', 'created_at']

        widgets = {

            # BASIC DETAILS
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),

            'insurance_valid_till': forms.DateInput(
                attrs={'type': 'date'}
            ),

        }


# ================================
# CAR IMAGE FORM
# ================================

class CarImageForm(forms.ModelForm):

    class Meta:
        model = CarImage
        fields = ['image', 'is_primary']


# ================================
# MULTIPLE IMAGE FORMSET
# ================================

CarImageFormSet = inlineformset_factory(

    parent_model=Car,
    model=CarImage,
    form=CarImageForm,

    fields=['image', 'is_primary'],

    extra=15,          # show 3 empty upload boxes
    can_delete=True   # allow delete image while editing

)