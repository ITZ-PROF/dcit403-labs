import os
from dotenv import load_dotenv
from litellm import completion
 
load_dotenv()
MODEL = os.getenv("LLM_MODEL")
 
resp = completion(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "In one sentence, what is an intelligent agent?"},
    ],
    temperature=1,
)
print(resp.choices[0].message.content)
print(resp.usage)



"""
for temperature = 0
answer 1 = An intelligent agent is an autonomous system that perceives its environment, processes information, and takes actions to achieve its goals.
Usage(completion_tokens=95, prompt_tokens=90)
answer 2 = An intelligent agent is an autonomous system that perceives its environment, processes information, and takes actions to achieve its goals.
Usage(completion_tokens=95, prompt_tokens=90)
answer 3 = An intelligent agent is an autonomous system that perceives its environment, processes information, and takes actions to achieve its goals.
Usage(completion_tokens=95, prompt_tokens=90)

for temperature =1
answer 1 = An intelligent agent is a system that perceives its environment through sensors, processes that information to make decisions or predictions, and acts on the world via actuators in order to achieve its goals.
Usage(completion_tokens=153, prompt_tokens=90)
answer 2 = An intelligent agent is an autonomous system that perceives its environment, reasons about it, and takes actions to achieve specific goals.
Usage(completion_tokens=62, prompt_tokens=90)
answer 3 = An intelligent agent is a computational entity that perceives its environment, processes that information, and autonomously takes actions to achieve defined goals.
Usage(completion_tokens=125, prompt_tokens=90)

"""