import hashlib

import magic
from django.core.exceptions import ValidationError


def validate_file_size(value):
    file_size = value.size

    if file_size > 51200000:
        raise ValidationError("File size must be less than 50mb")
    else:
        return value

def validate_magic_bytes(value):
    expected_types = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "text/plain"]

    actual_mime = magic.from_buffer(value.read(), mime=True)
    value.seek(0)
    if actual_mime not in expected_types:
        raise ValidationError("File type not supported")
    else:
        return value

def calculate_file_hash(file_obj):
    hasher = hashlib.sha256()
    file_obj.seek(0)
    hasher.update(file_obj.read())
    file_obj.seek(0)
    return hasher.hexdigest()