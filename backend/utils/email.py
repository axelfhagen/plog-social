import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import get_settings

settings = get_settings()


async def send_email(to_email: str, subject: str, html_content: str):
    """Send an email using SMTP"""
    message = MIMEMultipart("alternative")
    message["From"] = settings.smtp_from
    message["To"] = to_email
    message["Subject"] = subject

    html_part = MIMEText(html_content, "html")
    message.attach(html_part)

    await aiosmtplib.send(
        message,
        hostname=settings.smtp_host,
        port=settings.smtp_port,
        username=settings.smtp_user,
        password=settings.smtp_password,
        start_tls=True,
    )


async def send_magic_link(email: str, token: str):
    """Send a magic link email for authentication"""
    magic_link_url = f"{settings.frontend_url}/auth/verify?token={token}"

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Logg inn på Plog</title>
    </head>
    <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; padding: 40px; background-color: #f5f5f5;">
        <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 40px; border-radius: 8px;">
            <h1 style="font-size: 24px; margin-bottom: 20px;">Logg inn på Plog</h1>
            <p style="font-size: 16px; color: #666; margin-bottom: 30px;">
                Klikk på lenken nedenfor for å logge inn eller opprette en konto:
            </p>
            <a href="{magic_link_url}" style="display: inline-block; background-color: #000; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; font-weight: 500;">
                Logg inn
            </a>
            <p style="font-size: 14px; color: #999; margin-top: 30px;">
                Denne lenken utløper om 15 minutter.
            </p>
            <p style="font-size: 14px; color: #999;">
                Hvis du ikke ba om denne e-posten, kan du trygt ignorere den.
            </p>
        </div>
    </body>
    </html>
    """

    try:
        await send_email(email, "Logg inn på Plog", html_content)
    except Exception as e:
        print(f"\n{'='*80}")
        print(f"DEVELOPMENT MODE: Email sending failed, but here's your magic link:")
        print(f"Magic Link URL: {magic_link_url}")
        print(f"{'='*80}\n")

        # In development, don't raise the error - just print the link
        if settings.environment != "production":
            pass
        else:
            raise
