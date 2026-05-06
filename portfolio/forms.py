from django import forms
from .models import Contact, Project, Features


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ('name', 'email', 'message')


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ('project_title', 'project_name', 'project_description', 'project_image')


class FeaturesForm(forms.ModelForm):
    class Meta:
        model = Features
        fields = ('feature_name', 'feature_description')
