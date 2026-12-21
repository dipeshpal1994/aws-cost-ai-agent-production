
from slack_sdk import WebClient

def send_card(token, channel, blocks):
    WebClient(token=token).chat_postMessage(channel=channel, blocks=blocks)
