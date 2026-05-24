import cloudinary.uploader
from django.db import models
from django.contrib.auth.models import User
from cloudinary_storage.storage import RawMediaCloudinaryStorage

class VaultFile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=255, help_text="Give your file a descriptive name")
    document = models.FileField(upload_to='vault/', storage=RawMediaCloudinaryStorage())
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title

    # Override the default delete method
    def delete(self, *args, **kwargs):
        if self.document:
            try:
                # self.document.name contains the Cloudinary public_id
                # resource_type='raw' is required because we used RawMediaCloudinaryStorage
                cloudinary.uploader.destroy(self.document.name, resource_type='raw')
            except Exception as e:
                # Print the error to your server logs if the Cloudinary API fails
                print(f"Error deleting file from Cloudinary: {e}")
                
        # Call the parent class's delete method to remove the database record
        super().delete(*args, **kwargs)