from django.template import Context
from django.template.loader import render_to_string
from django.core.mail import EmailMessage
from django.conf import settings


def _send_email(email, **kwargs):
    context = {
        'email': email
    }

    email_subject = 'Test Email'
    email_body = render_to_string('api/email_message.txt', context)

    email = EmailMessage(
        email_subject, email_body,
        settings.DEFAULT_FROM_EMAIL, [email, ],
    )
    return email.send(fail_silently=False)
