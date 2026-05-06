from django.db import models


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    sent_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    project_title = models.CharField(max_length=100, blank=True, null=True)
    project_name = models.CharField(max_length=100, blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    project_image = models.ImageField(upload_to='project_images/', blank=True, null=True)
    project_github_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.project_name


class Features(models.Model):
    features2project = models.ForeignKey('Project', on_delete=models.CASCADE, related_name='project2features',
                                         null=True)
    feature_name = models.CharField(max_length=100)
    feature_description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.feature_name
