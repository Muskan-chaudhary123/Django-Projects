from django.shortcuts import render
from django.http import HttpResponse
from django.core.mail import  EmailMultiAlternatives
from django.template.loader import render_to_string

# Create your views here.

def send_bulk_emails(request):
    subject = 'Hello from Django'
    message = 'This is a test email sent from Django.'
    from_email = 'chaudharymuskan713@gmail.com'
    recipient_list = ['chaudhrykhushi13@gmail.com', 'chaudhrykhushi132@gmail.com', 'chaudhrykhushi131@gmail.com']

    html_content = render_to_string('email_template.html', {'message': message})
    email = EmailMultiAlternatives(subject, message, from_email, recipient_list)
    email.attach_alternative(html_content, "text/html")
    email.send()
    return HttpResponse("Bulk email sent successfully!")
