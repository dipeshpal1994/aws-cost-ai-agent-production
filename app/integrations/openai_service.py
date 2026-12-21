
from openai import OpenAI
client = OpenAI()

def explain(data):
    r = client.responses.create(model='gpt-5', input=f'Explain AWS cost changes: {data}')
    return r.output_text
