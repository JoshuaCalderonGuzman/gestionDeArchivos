from django.shortcuts import render

from django.views.generic.edit import FormView,DeleteView
from django.views.generic.list import ListView
from django.urls import reverse_lazy
from .forms import UploadForm
from .models import Upload

# Create your views here.
class UploadView(FormView):
    template_name = 'uploader/upload.html'
    form_class = UploadForm
    success_url = reverse_lazy('upload')

    def form_valid(self, form):
        for file in self.request.FILES.getlist('files'):
            Upload.objects.create(file=file)
        return super().form_valid(form)

class UploadListView(ListView):
    model = Upload
    template_name = 'uploader/list.html'
    context_object_name = 'uploads'
    ordering = ['-uploaded_at']

class UploadDeleteView(DeleteView):
    model = Upload
    template_name = 'uploader/confirm_delete.html'
    success_url = reverse_lazy('list')

    def get_queryset(self):
        return super().get_queryset().filter(id=self.kwargs['pk'])