
import os
import smtplib
import ssl
from dotenv import load_dotenv

load_dotenv()

email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_APP_PASSWORD", "").replace(" ", "")

if not email or not password:
    print("Missing Gmail credentials in .env")
else:
    try:
        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            timeout=20,
            context=ssl.create_default_context()
        ) as server:

            print("1. Connected to Gmail SMTP")

            server.ehlo()
            print("2. SMTP handshake successful")

            server.login(email, password)
            print("3. Gmail authentication successful!")

    except Exception as error:
        print("SMTP TEST FAILED")
        print("Error type:", type(error).__name__)
        print("Error:", repr(error))
