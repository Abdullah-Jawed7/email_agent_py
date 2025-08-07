from agents import Runner
from config import config
from agent import Triage_Agent


result = Runner.run_sync(Triage_Agent,"I am Abdullah ,want to send email to my friend Ahmed at:ahmed@example.com , asking him about its job , career and asking him what field does he were thinking to pursue in his graduation and which list of universities he were thinking that's good   .",run_config=config) 
print(result.final_output)
# I am Abdullah ,want to send email to my friend Ahmed at:ahmed@example.com , asking him is he available on this weekend so we were together learn and explore about newer technologies such as Artificial Intelligence and Data Science .
# "I am Abdullah student of class 12 CS , Write an email to my principle (Mr Jalal Bhayo) requesting him to arrange Picnic for students"
# "I am Ali , Write an email to my HR (Mr Abdullah Jawed) requesting a leave for 3 days from 20 to 13 of august due to a family emergency."
# I am khalid ,want to send email to my friend Abdullah at:abdullah@example.com , asking him is about his experience at his last job and how does he think to start entrepreneurship  and start his startup , and asking hows his startup are going and what does his startup serves