import logging

from fastapi import FastAPI

from models import Form
from services.email_service import EmailService

app = FastAPI(title="Self-Presentation API")
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)
logging.BASIC_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"


@app.post("/send_message")
async def send_message(form: Form):
    logger.info("send_message")
    email_service = EmailService()
    await email_service.send_email(
        name=form.name,
        phone=form.phone,
        email=form.email,
        comment=form.comment,
    )
    return {
        "message": "Feedback received",
        "data": form.model_dump(),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
