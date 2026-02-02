from slack_sdk import WebClient
from config import SLACK_BOT_TOKEN

client = WebClient(token=SLACK_BOT_TOKEN)

def send_to_slack(channel, message):
    client.chat_postMessage(
        channel=channel,
        text=message
    )
