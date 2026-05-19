import logging
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import aiosmtplib
from fastapi import HTTPException

from models import env

logger = logging.getLogger(__name__)


class EmailService:
    def __init__(self):
        self.SMTP_HOST = env.email.smtp_host
        self.SMTP_PORT = env.email.smtp_port
        self.SMTP_USER = env.email.smtp_user
        self.SMTP_PASSWORD = env.email.smtp_password
        self.logger = logging.getLogger(__name__)

    async def _build_message(
        self,
        subject: str,
        text: str,
        from_email: str,
        to_email: str,
    ) -> MIMEMultipart:
        msg = MIMEMultipart()
        msg["From"] = from_email
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(text, "plain", "utf-8"))
        return msg

    async def send_email(
        self,
        name: str,
        phone: str,
        email: str,
        comment: str,
    ) -> None:
        self.logger.info("send_email")
        msg_text = f"Name: {name}\nPhone: {phone}\nEmail: {email}\nComment: {comment}"
        msg_to_owner = await self._build_message(
            subject="Feedback",
            text=msg_text,
            from_email=self.SMTP_USER,
            to_email=self.SMTP_USER,
        )
        msg_to_sender = await self._build_message(
            subject="Feedback",
            text=msg_text,
            from_email=self.SMTP_USER,
            to_email=email,
        )
        try:
            async with aiosmtplib.SMTP(
                hostname=self.SMTP_HOST,
                port=self.SMTP_PORT,
                timeout=15,
                use_tls=True,
            ) as smtp:
                self.logger.debug("logging in")
                await smtp.login(self.SMTP_USER, self.SMTP_PASSWORD)
                self.logger.debug("sending to owner")
                await smtp.send_message(msg_to_owner)
                self.logger.debug("sending to sender")
                await smtp.send_message(msg_to_sender)

        except aiosmtplib.SMTPException as e:
            logger.exception("SMTP error while sending email")
            raise HTTPException(status_code=500, detail="SMTP error")

        except Exception as e:
            logger.exception("Unexpected error while sending email")
            raise HTTPException(status_code=500, detail="Unexpected error")
