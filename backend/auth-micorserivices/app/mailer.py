import ssl
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
import aiosmtplib
from config import settings


async def send_email(to: str, subject: str, html: str):
    message = EmailMessage()

    # ВАЖНО: красивый From (Mail.ru без этого режет)
    message["From"] = f"AVS Auth <{settings.SMTP_USER}>"
    message["To"] = to
    message["Subject"] = subject

    # ОБЯЗАТЕЛЬНЫЕ заголовки
    message["Date"] = formatdate(localtime=True)
    message["Message-ID"] = make_msgid()

    # ОБЯЗАТЕЛЬНО обычный текст
    message.set_content(
        "Your confirmation code is inside the email.\n"
        "If you did not request this message, just ignore it."
    )

    # HTML-версия
    message.add_alternative(html, subtype="html")

    # SSL контекст (для macOS + Yandex)
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    await aiosmtplib.send(
        message,
        hostname=settings.SMTP_HOST,     # smtp.yandex.ru
        port=int(settings.SMTP_PORT),    # 465
        username=settings.SMTP_USER,
        password=settings.SMTP_PASSWORD,
        use_tls=True,
        tls_context=context,
        timeout=20,
    )
