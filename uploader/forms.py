from django import forms

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault('widget', MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result

class UploadForm(forms.Form):
    files = MultipleFileField(label='Selecciona archivos (imágenes o PDFs)')

    def clean_files(self):
        files = self.cleaned_data['files']
        allowed_types = ['application/pdf']
        allowed_types += [f'image/{fmt}' for fmt in ['jpeg', 'png', 'gif', 'bmp', 'jpg', 'svg+xml', 'tiff', 'webp']]
        for file in files:
            if file.content_type not in allowed_types:
                raise forms.ValidationError(f"El archivo '{file.name}' no es una imagen o PDF válido (tipo: {file.content_type}).")
        return files