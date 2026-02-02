from datetime import datetime
from notion_client import Client
from config import NOTION_TOKEN, NOTION_DATABASE_ID

notion = Client(auth=NOTION_TOKEN)

def notion_create_task(task_name, assignee_name):
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    notion.pages.create(
        parent={"database_id": NOTION_DATABASE_ID},
        properties={
            "Name": {
                "title": [{"text": {"content": task_name}}]
            },
            "Assigned To": {
                "rich_text": [{"text": {"content": assignee_name}}]
            },
            "Status": {
                "status": {"name": "To-do"} 
            },
            "Meeting Date": {
                "date": {"start": today}
            }
        }
    )