import asyncio
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import aiosmtplib

from models import env


async def test():
    smtp_config = {
        "hostname": env.email.smtp_host,
        "port": env.email.smtp_port,
        "timeout": 15,
    }

    # Если порт 465 — сразу SSL, иначе STARTTLS
    if env.email.smtp_port == 465:
        smtp_config["use_tls"] = True
    else:
        smtp_config["use_tls"] = False

    print(
        f"Connecting to {smtp_config['hostname']}:{smtp_config['port']} (use_tls={smtp_config['use_tls']})"
    )

    async with aiosmtplib.SMTP(**smtp_config) as smtp:
        # Если порт 587 — поднимаем TLS вручную
        if env.email.smtp_port != 465:
            print("Starting TLS...")
            await smtp.starttls()

        print("Logging in...")
        await smtp.login(env.email.smtp_user, env.email.smtp_password)
        print("✅ Logged in")

        msg = MIMEMultipart()
        msg["From"] = env.email.smtp_user
        msg["To"] = env.email.smtp_user
        msg["Subject"] = "Test from aiosmtplib"
        msg.attach(MIMEText("Testing async SMTP", "plain", "utf-8"))

        print("Sending...")
        await smtp.send_message(msg)  # recipients и sender берутся из заголовков
        print("✅ Sent")


asyncio.run(test())
