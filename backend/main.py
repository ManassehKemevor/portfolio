
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import os
import smtplib
from fastapi.middleware.cors import CORSMiddleware
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Portfolio API",
    description="Backend for my personal portfolio",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:3000",
    "http://localhost:3000",
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "https://manassehkemevor.github.io"
],
    allow_credentials=False,
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)



def send_email(name: str, sender_email: str, message: str):
    email = EmailMessage()

    email["Subject"] = f"Portfolio Contact: Message from {name}"
    email["From"] = os.getenv("EMAIL_ADDRESS")
    email["To"] = os.getenv("RECEIVER_EMAIL")
    email["Reply-To"] = sender_email

    email.set_content(
        f"""
        You have received a new message through your portfolio.

        Name: {name}
        Email: {sender_email}

        Message:
        {message}
        """
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com", 465, timeout=20
    ) as server:

        server.login(
            os.getenv("EMAIL_ADDRESS"),
            os.getenv("EMAIL_APP_PASSWORD").replace(" ", "")
        )

        server.send_message(email)


@app.get("/")
def home():
    return {
        "message": "Portfolio API is running successfully!"
    }


class ContactMessage(BaseModel):
    name: str
    email: str
    message: str





@app.post("/contact")
def receive_message(contact: ContactMessage):
    try:
        send_email(
            name=contact.name,
            sender_email=contact.email,
            message=contact.message
        )

        return {
            "status": "success",
            "message": "Your message has been sent successfully!"
        }

    except  Exception as e:
        print("EMAIL ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="Unable to send your message. Please try again later."
        )
