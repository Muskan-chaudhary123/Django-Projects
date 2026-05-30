from django.shortcuts import render

from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.conf import settings
from django.http import HttpResponse

# def send_test_email(request):
#     subject = 'Hello from Django'
#     message = 'This is a test email sent from a Django view.'
#     from_email = settings.EMAIL_HOST_USER
#     recipient_list = ['meenakshichaudary028@gmail.com' , 'chaudhrykhushi13@gmail.com']

#     send_mail(subject, message, from_email, recipient_list)
#     return HttpResponse('Email sent successfully!')

def send_test_email(request):
    subject = 'Hello from Django'
    message = render_to_string('email_template.html', {'name': 'Muskan Chaudhary' , 'cource' : 'Django'})
    from_email = settings.EMAIL_HOST_USER        
    recipient_list = ['meenakshichaudary028@gmail.com' , 'chaudhrykhushi13@gmail.com']
    email = EmailMessage(subject, message, from_email, recipient_list)
    email.content_subtype = 'html'  # Set the content type to HTML
    email.send()
    return HttpResponse('Email sent successfully!')
