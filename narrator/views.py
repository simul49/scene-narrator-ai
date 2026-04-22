from django.shortcuts import render
from django.core.files.storage import FileSystemStorage

from .yolo_utils import detect_objects
from .llm_utils import generate_description

def upload_image(request):
    context = {}

    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']

        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        filepath = fs.path(filename)

        # YOLO detection
        objects = detect_objects(filepath)

        # LLM description
        description = generate_description(objects)

        context['image_url'] = fs.url(filename)
        context['objects'] = objects
        context['result'] = description

    return render(request, 'narrator/upload.html', context)