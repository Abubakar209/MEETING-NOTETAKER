 ## Meeting Notetaker AI Agent
An autonomous, stateful AI agent built with LangGraph and Gemini 2.0 Flash that transforms meeting audio into structured project management data. This agent transcribes speech, generates summaries, and automatically syncs tasks to Notion, Slack, and Email.

## Features
Autonomous Orchestration: Uses a Directed Acyclic Graph (DAG) via LangGraph to manage state and handle multi-stage processing.

**Intelligent Transcription**: Leverages OpenAI Whisper for high-accuracy, local Speech-to-Text (STT).

**Pro-Grade Summarization**: Generates concise 3-sentence meeting recaps and extracts key decisions using Gemini 2.0 Flash.

**Structured Task Extraction**: Employs custom "Pipe-Separator" logic to identify assignees and tasks for clean database injection.

**Multi-Channel Dispatch**:

**Notion**: Creates rows with Assignee, Status, and Date properties.

**Slack**: Sends instant notifications to team channels.

**Email**: Delivers a full meeting recap via SMTP.

## Tech Stack
**Framework**: LangGraph / LangChain

**LLM**: Google Gemini 2.0 Flash

**STT**: OpenAI Whisper

**Database**: Notion API

**Communication**: Slack SDK & SMTP

 ## Prerequisites
**Python 3.10+**

API Keys for Google Gemini, Notion, and Slack.

 ## Installation & Setup
**Clone the repository**:

Bash

git clone https://github.com/Abubakar209/MEETING-NOTETAKER.git
cd MEETING-NOTETAKER
Install Dependencies:

Bash

pip install -r requirements.txt
Configuration:

Create a config.py (or use environment variables) to store your API keys.

Note: config.py is excluded from Git for security.

Run the Agent:

Bash

python main.py
 Workflow Architecture
Transcription: Converts .wav audio to text.

Summarization: Distills the transcript into key points.

Action Extraction: Identifies [Assignee] | [Task] patterns.

Integration Loop: Dispatches data to Notion, Slack, and Email simultaneously.

Developed by Abubakar - Built for the future of automated project management.
