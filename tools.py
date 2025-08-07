from agents import function_tool
import smtplib
import os

@function_tool
def Email_Sender_tool(email:str,subject:str,email_content:str) -> bool:
    print('running get_sum tool...')
    

    sender = f"'Abdullah Jawed' <{os.getenv("SMTP_MAIL")}>"
    text = f"Subject: {subject}\n\n{email_content}"
    server= smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(os.getenv("SMTP_MAIL") ,os.getenv("SMTP_PASS"))
    server.sendmail(sender,email,text)
    print("successfully")
    return f"email sended successfully to {email}"

