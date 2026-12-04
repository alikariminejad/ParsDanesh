from rest_framework import serializers

from .models import Document
from . import validators


class DocumentUploadSerializer(serializers.ModelSerializer):

    clearance_level = serializers.IntegerField(default=1)

    class Meta:
        model = Document
        fields = ['title', 'file', 'department', 'clearance_level']

    def validate_file(self, file):
        validators.validate_file_size(file)
        validators.validate_magic_bytes(file)
        return file

class DocumentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['id', 'title', 'file', 'file_type', 'status', 'created_at']