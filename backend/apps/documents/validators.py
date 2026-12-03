from django.core.exceptions import ValidationError


def validate_file_size(value):
    file_size = value.size

    if file_size > 51200000:
        raise ValidationError("File size must be less than 50mb")
    else:
        return value

def validate_magic_bytes(value):
    expected_types = ["PDF", "DOCX", "TXT"]
