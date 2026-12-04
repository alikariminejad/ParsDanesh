from rest_framework import generics, status
from rest_framework.response import Response

from .services import DocumentService
from .serializers import DocumentUploadSerializer, DocumentDetailSerializer


class DocumentUploadView(generics.CreateAPIView):
    serializer_class = DocumentUploadSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = DocumentService().create_document(request.user, serializer.validated_data)
        return Response(DocumentDetailSerializer(data).data, status=status.HTTP_201_CREATED)