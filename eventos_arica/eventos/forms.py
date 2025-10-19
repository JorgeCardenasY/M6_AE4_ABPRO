from django import forms
from .models import Eventos
import datetime

class EventosForm(forms.ModelForm):
    class Meta:
        model = Eventos
        fields = ['nombre', 'fecha', 'ubicacion', 'descripcion']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }
    def clean_fecha(self):
        fecha = self.cleaned_data.get('fecha')
        if fecha is None:
            raise forms.ValidationError("La fecha es obligatoria.")
        elif fecha < datetime.date.today():
            raise forms.ValidationError("La fecha no puede ser en el pasado.")
        return fecha
    