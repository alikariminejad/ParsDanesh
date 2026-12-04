from django.db import models
from django.contrib.postgres.search import SearchVectorField
from core.models import BaseModel
from pgvector.django import VectorField, HnswIndex
from django.contrib.postgres.indexes import GinIndex


class Document(BaseModel):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='documents/%Y/%m/%d')
    file_hash = models.CharField(unique=True, max_length=64)
    file_type = models.CharField(choices=[('pdf', 'PDF'), ('docx', 'DOCX'), ('txt', 'TXT')], max_length=4)
    file_size = models.PositiveIntegerField()
    department = models.ForeignKey('accounts.Department', on_delete=models.SET_NULL, null=True)
    clearance_level = models.IntegerField()
    uploaded_by = models.ForeignKey('accounts.User',  on_delete=models.SET_NULL, null=True)
    status = models.CharField(choices=[("COMPLETED","Completed"), ("PROCESSING", "Processing"), ("PENDING","Pending"), ("FAILED", "Failed")], default="PENDING", max_length=10)
    error_log = models.TextField(null=True, blank=True)
    total_pages = models.PositiveIntegerField(default=0)
    total_chunks = models.PositiveIntegerField(default=0)
    celery_task_id = models.CharField(blank=True, max_length=255)

class DocumentChunk(BaseModel):
    document = models.ForeignKey('Document', on_delete=models.CASCADE)
    chunk_index = models.PositiveIntegerField()
    page_number = models.PositiveIntegerField()
    raw_text = models.TextField()
    normalized_text = models.TextField()
    token_count = models.PositiveIntegerField()
    metadata = models.JSONField(blank=True)
    embedding = VectorField(dimensions=1024)
    search_vector = SearchVectorField()

    class Meta:
        indexes = [
            HnswIndex(
                name="vector_index",
                fields=["embedding"],
                m=16,
                ef_construction=64,
                opclasses=["vector_cosine_ops"],
            ),
            GinIndex(
                name='search_vector',
                fields=['search_vector'])
        ]