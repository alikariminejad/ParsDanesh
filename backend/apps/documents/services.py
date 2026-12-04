from .validators import calculate_file_hash
from .models import Document
from rest_framework.exceptions import ValidationError
import os
from django.db import transaction


class DocumentService:
    @transaction.atomic
    def create_document(self, user, validated_data):
        file = validated_data['file']
        file_hash = calculate_file_hash(file)
        if Document.objects.filter(file_hash=file_hash).exists():
            raise ValidationError('Document already exists')
        file_type = os.path.splitext(file.name)[1][1:]
        file_size = file.size
        document = Document(
            title=validated_data['title'],
            file=file,
            file_hash=file_hash,
            file_type=file_type,
            file_size=file_size,
            status="PENDING",
            uploaded_by=user,
            clearance_level=validated_data['clearance_level'],
            department=validated_data.get('department')
        )
        document.save()
        return document