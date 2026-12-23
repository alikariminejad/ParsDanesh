import uuid

from celery import shared_task
import logging
from .models import Document

logger = logging.getLogger(__name__)

@shared_task(bind=True)
def process_document_task(self, document_id: uuid.UUID):
    try:
        doc = Document.objects.get(id=document_id)
        doc.status = 'PROCESSING'
        update_fields = ['status', 'updated_at']
        doc._do_update(update_fields)
        logger.info('Document {} has been processed'.format(document_id))
        doc.status = 'COMPLETED'
        doc.celery_task_id = self.request.id
        update_fields = ['status', 'updated_at', 'celery_task_id']
        doc._do_update(update_fields)
        return {"document_id": document_id, "status": doc.status}
    except Document.DoesNotExist:
        doc = Document.objects.get(id=document_id)
        doc.status = 'FAILED'
        update_fields = ['status', 'updated_at']
        doc._do_update(update_fields)
        logger.info('Document {} has been failed'.format(document_id))

    except Exception as e:
        if Document.objects.get(id=document_id):
            doc = Document.objects.get(id=document_id)
            doc.status = 'FAILED'
            doc.error_log = f"{type(e).__name__}: {e}"
            update_fields = ['status', 'updated_at']
            doc._do_update(update_fields)
            logger.info('Document {} has been failed'.format(document_id))
        else:
            logger.info('Document {} does not exist'.format(document_id))