from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import UploadedFile
import json

def home(request):
    files = UploadedFile.objects.all()
    return render(request, 'file_upload/home.html', {'files': files})

@csrf_exempt
def upload_file(request):
    if request.method == 'POST':
        if 'file' in request.FILES:
            uploaded_file = request.FILES['file']
            file_obj = UploadedFile.objects.create(file=uploaded_file)
            
            return JsonResponse({
                'success': True,
                'filename': file_obj.filename,
                'file_size': file_obj.file_size,
                'uploaded_at': file_obj.uploaded_at.strftime('%d/%m/%Y %H:%M:%S')
            })
        else:
            return JsonResponse({'success': False, 'error': 'Nenhum arquivo enviado'})
    
    return JsonResponse({'success': False, 'error': 'Método não permitido'})
