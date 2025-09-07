import os
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage

load_dotenv()


def send_email(broken_websites, testing_time, error_logger=None, info_logger=None):
    try:
        email = os.getenv('EMAIL')
        receiver_email = os.getenv('RECEIVER_EMAIL')
        app_password = os.getenv('APP_PASSWORD')

        # Check if credentials exist
        if not all([email, receiver_email, app_password]):
            if error_logger:
                error_logger.error("Missing email credentials in .env file")
            return False

        subject = '[IMPORTANT] Websites are down!'
        websites = '\n'.join(broken_websites)
        email_body = f'The following websites are down:\n\n{websites}\n\nTime of testing: {testing_time}'

        message = EmailMessage()
        message['from'] = email
        message['to'] = receiver_email
        message['subject'] = subject
        message.set_content(email_body)

        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(email, app_password)
            server.send_message(message)

        if info_logger:
            info_logger.info(f"Email sent successfully for {len(broken_websites)} broken websites")
        return True

    except Exception as e:
        if error_logger:
            error_logger.error(f"Failed to send email: {e}")
        return False