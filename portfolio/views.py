from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import EmailMessage
from portfolio.forms import ContactForm
from django.template.loader import render_to_string
from django.conf import settings
from django.contrib import messages
from .models import Project, Features


def home(request):
    context = {}
    return render(request, 'portfolio/home.html', context)


def about(request):
    context = {}
    return render(request, 'portfolio/about.html', context)


def services(request):
    context = {}
    return render(request, 'portfolio/services.html', context)


def mywork(request):
    portfolios = Project.objects.all()
    context = {
        'portfolios': portfolios,
    }
    return render(request, 'portfolio/myWork.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            form.save()
            context = {
                'name': name,
                'email': email,
                'message': message,
            }
            html_message = render_to_string('portfolio/email_notif.html', context)
            subject = 'Message from Portfolio Website'
            email_recipient = "setiawankchan@gmail.com"
            email = EmailMessage(
                subject=subject,
                body=html_message,
                from_email=settings.EMAIL_HOST_USER,
                to=[email_recipient],
            )
            email.content_subtype = 'html'
            email.send(fail_silently=False)
            messages.success(request, 'Your message has been sent successfully.')
            return redirect('home')
        else:
            messages.error(request, 'Invalid form data.')
            form = ContactForm(request.POST)
            context = {
                'form': form,
            }
            return render(request, 'portfolio/contact.html', context)
    form = ContactForm()
    context = {
        'form': form,
    }
    return render(request, 'portfolio/contact.html', context)


def myproject(request, id):
    project = get_object_or_404(Project, id=id)
    features = Features.objects.filter(features2project=project)
    context = {
        'project': project,
        'features': features,
    }
    return render(request, 'portfolio/myproject.html', context)


def change_theme(request):
    request.session["is_dark_mode"] = not request.session.get("is_dark_mode", False)
    referer = request.META.get("HTTP_REFERER")
    return HttpResponseRedirect(referer if referer else "/")
