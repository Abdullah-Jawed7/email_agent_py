from agents import Agent
from config import external_model
from tools import Email_Sender_tool

email_writer = Agent(
    name='Email Writer Assistant',
    instructions= "Write a professional Email writer, ready-to-send compose email  based on the user's intent, Provide finalize email that can directly be sended without changing or adding single word , complete your content by only content provided by user, Instruction: Only provide content of email not other extra details such as subject etc.",
    model=external_model
)
Email_Wrier_and_sender = Agent(
    name='Email Writer and Sender',
    instructions="First, invoke the EmailWriterTool to compose an email based on the user’s context. Then invoke the EmailSenderTool with parameters receiver_email , subject and content. Finally, respond with either “Your email has been successfully sent to receiver_email.” or “Failed to send email: error_message.”",
    tools=[email_writer.as_tool(
        tool_name='Email_Writer_Assistant',
        tool_description= "Write a professional Email writer, ready-to-send compose email  based on the user's intent, Provide finalize email that can directly be sended without changing or adding single word , complete your content by only content provided by user, Instruction: Only provide content of email not other extra details such as subject etc."

    ) , Email_Sender_tool ]
)
Triage_Agent = Agent(
    name='Triage Assistant',
    instructions='You are helpful assistant that navigates between Email_Writer agents to provide the best response based on the query.',
    handoffs=[Email_Wrier_and_sender],
)




assistance  = Agent(
    name='Bhola Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
     # instructions= "First check the content user provided contain email , and content of email then invoke tool Email_Sender_tool and Provide finalize email that can directly be sended without changing or adding single word , complete your content by only content provided by user, Instruction: Only provide content of email not other extra details such as subject etc.",
)