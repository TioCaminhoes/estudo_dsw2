from django import forms
from Event.models import Event

class EventForm(forms.ModelForm):
    title = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label='Título'
    )
    capacity = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        label='Capacidade'
    )
    date = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        label='Data e Hora'
    )
    is_online = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label='Online'
    )
    link = forms.URLField(
        required=False,
        widget=forms.URLInput(attrs={'class': 'form-control'}),
        label='Link do Evento'
    )

    class Meta:
        model = Event
        fields = ['title', 'capacity', 'date', 'is_online', 'link']

    def clean(self):
        cleaned_data = super().clean()
        is_online = cleaned_data.get('is_online')
        link = cleaned_data.get('link')

        if is_online and not link:
            self.add_error('link', 'O link do evento é obrigatório para eventos online.')

    def clean_title(self):
        title = self.cleaned_data.get('title')
        title = title.strip()

