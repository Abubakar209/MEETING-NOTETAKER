import time
from graph.workflow import build_graph
from integrations.slack_tool import send_to_slack
from integrations.email_tool import send_email
from integrations.notion_tool import notion_create_task

def run_agentic_meeting_notetaker():
    # 1. Initialize the LangGraph Application
    app = build_graph()
    
    # 2. Input: Path  audio file
    inputs = {"audio_path": "data/meeting_audio.wav"}
    
    # 3. Execute the Graph
    print("🚀 Starting Agentic Workflow...")
    try:
        final_state = app.invoke(inputs)
    except Exception as e:
        print(f"❌ Error during workflow execution: {e}")
        return

    # 4. Extract results from the State
    summary = final_state.get("summary", "No summary generated.")
    actions = final_state.get("actions", "")

    print("📤 Dispatching to Tools...")
    
    # --- SLACK DISPATCH ---
    
    try:
        send_to_slack("#bot", f"📝 *Meeting Summary*:\n{summary}\n\n✅ *Action Items*:\n{actions}")
        print("✅ Slack message sent.")
    except Exception as e:
        print(f"⚠️ Slack Error: {e}")

    # --- EMAIL DISPATCH ---
    try:
        send_email("Meeting Recap", f"{summary}\n\nActions:\n{actions}")
        print("✅ Email sent.")
    except Exception as e:
        print(f"⚠️ Email Error: {e}")

    # --- NOTION DISPATCH (Pro Cleaning) ---
    print("📓 Updating Notion Database...")
    
    # Split the AI output into individual lines
    action_lines = actions.split("\n")
    
    for line in action_lines:
        clean_line = line.strip()
        
        # We only process lines that have the '|' separator (Name | Task)
        if "|" in clean_line:
            # Remove bullet points (- or *) and split the name from the task
            parts = clean_line.lstrip("- *").split("|")
            
            if len(parts) == 2:
                assignee = parts[0].strip()
                task = parts[1].strip()
                
                # Remove bold markers (**) if the AI added them
                assignee = assignee.replace("**", "")
                task = task.replace("**", "")

                try:
                    # Calling the updated tool with 2 arguments
                    notion_create_task(task, assignee)
                    print(f"  ✨ Added to Notion: {task} (Assigned: {assignee})")
                    # Small sleep to prevent Notion API rate limits
                    time.sleep(0.5) 
                except Exception as e:
                    print(f"  ❌ Notion Error for task '{task}': {e}")

    print("\n🏁 Process Complete. Your Ferrari is parked and the database is updated!")

if __name__ == "__main__":
    run_agentic_meeting_notetaker()