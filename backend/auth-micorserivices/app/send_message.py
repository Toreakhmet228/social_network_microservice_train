from fastapi import BackgroundTasks
import random
from mailer import send_email

def send_generated_number(background_tasks: BackgroundTasks, email: str) -> int:
    num = random.randint(1000, 9999)
    html = f"<p>Your confirmation code is: <b>{num}</b></p>"
    background_tasks.add_task(send_email, email, "Confirmation Code", html)
    return num

def send_welcome_email(background_tasks: BackgroundTasks, email: str, name: str = "User") -> None:
    html = f"""
    <h1>Welcome, {name} 👋</h1>
    <p>Your account has been created successfully.</p>
    """
    background_tasks.add_task(send_email, email, "Welcome to AVS", html)
