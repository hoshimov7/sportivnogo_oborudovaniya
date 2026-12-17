from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .models import Warehouse


class UploadFileTests(TestCase):
    def test_upload_file_imports_warehouse_row(self):
        uploaded_file = SimpleUploadedFile(
            "warehouse.txt",
            b"item-1,Training ball,2,12.50,2",
            content_type="text/plain",
        )

        response = self.client.post(
            reverse("upload_file"),
            {"file": uploaded_file},
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Warehouse.objects.filter(
                code_obo="item-1",
                name="Training ball",
                count=2,
                price="12.50",
                ostatok="2",
            ).exists()
        )
