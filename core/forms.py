from django import forms
from .models import Region, District, PropertyType


class PredictionForm(forms.Form):
    """Ko'chmas mulk narxi prognozi uchun forma"""

    region = forms.ModelChoiceField(
        queryset=Region.objects.all(),
        label="Viloyat",
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'id_region',
        }),
        empty_label="Viloyatni tanlang..."
    )

    district = forms.ModelChoiceField(
        queryset=District.objects.none(),
        label="Tuman/Shahar",
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'id_district',
        }),
        empty_label="Tumanni tanlang..."
    )

    property_type = forms.ModelChoiceField(
        queryset=PropertyType.objects.all(),
        label="Mulk turi",
        widget=forms.Select(attrs={
            'class': 'form-select',
        }),
        empty_label="Mulk turini tanlang..."
    )

    area = forms.FloatField(
        label="Maydon (m²)",
        min_value=1,
        max_value=10000,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masalan: 65',
            'step': '0.1',
        })
    )

    current_price = forms.FloatField(
        label="Joriy 1 m² narxi (so'm)",
        min_value=100000,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masalan: 5000000',
            'step': '100000',
        })
    )

    demand = forms.FloatField(
        label="Talab indeksi",
        min_value=0,
        max_value=100,
        initial=60,
        widget=forms.NumberInput(attrs={
            'class': 'form-range',
            'type': 'range',
            'min': '0',
            'max': '100',
            'step': '1',
            'id': 'id_demand',
        })
    )

    supply = forms.FloatField(
        label="Taklif indeksi",
        min_value=0,
        max_value=100,
        initial=40,
        widget=forms.NumberInput(attrs={
            'class': 'form-range',
            'type': 'range',
            'min': '0',
            'max': '100',
            'step': '1',
            'id': 'id_supply',
        })
    )

    inflation_rate = forms.FloatField(
        label="Yillik inflyatsiya (%)",
        min_value=0,
        max_value=100,
        initial=12.0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masalan: 12',
            'step': '0.1',
        })
    )

    currency_impact = forms.FloatField(
        label="Valyuta kursi ta'siri",
        min_value=-10,
        max_value=10,
        initial=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-range',
            'type': 'range',
            'min': '-10',
            'max': '10',
            'step': '0.5',
            'id': 'id_currency',
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'region' in self.data:
            try:
                region_id = int(self.data.get('region'))
                self.fields['district'].queryset = District.objects.filter(region_id=region_id)
            except (ValueError, TypeError):
                pass


class CompareForm(forms.Form):
    """Hududlarni taqqoslash formasi"""

    regions = forms.ModelMultipleChoiceField(
        queryset=Region.objects.all(),
        label="Viloyatlarni tanlang",
        widget=forms.SelectMultiple(attrs={
            'class': 'form-select',
            'size': '6',
        })
    )

    property_type = forms.ModelChoiceField(
        queryset=PropertyType.objects.all(),
        label="Mulk turi",
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select',
        }),
        empty_label="Barcha turlar"
    )
