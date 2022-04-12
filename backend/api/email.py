from django.template.loader import render_to_string
from django.core.mail import EmailMessage


def _send_email(email_data, **kwargs):

    email_body = render_to_string(email_data["template"], email_data)

    email_msg = EmailMessage(
        subject=email_data["subject"],
        body=email_body,
        to=email_data["to_address"],
    )
    return email_msg.send(fail_silently=False)
