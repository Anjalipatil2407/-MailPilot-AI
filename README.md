# MailPilot AI 📩

**AI-Powered Email Classification and Response Automation**

MailPilot AI is an AI-powered email management project that analyses emails, identifies their category and priority, and recommends the appropriate action using an n8n automation workflow.

## ✨ Features

- Email classification using AI.
- Priority detection: High, Medium, and Low.
- Automatic email summarisation.
- Suggested actions such as Reply, Escalate, and Review.
- AI-generated email replies.
- Human approval before sending email replies.
- Streamlit-based user interface.
- n8n workflow automation with Gmail integration.

## 🛠️ Technologies Used

- Python
- Streamlit
- n8n
- AI Agent
- Gmail Integration
- REST API

## ⚙️ How It Works

1. User enters sender, subject, and email content.
2. Streamlit sends the email details to an n8n webhook.
3. The AI Agent analyses the email.
4. The system identifies category, priority, required action, summary, and reasoning.
5. Based on priority, the workflow follows the appropriate route.
6. For applicable replies, human approval is required before Gmail sends the response.

## 🚀 Run Locally

Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MailPilot-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your private n8n webhook URL in the application settings.

Run the application:

```bash
streamlit run app.py
```

## 🌐 Live Demo

🚀 [Click here to try MailPilot AI](https://kateqcbifomg3d2hnasnf.streamlit.app)



## ⚠️ Limitations

- Emails are submitted manually through the interface.
- AI-generated classifications may require human review.
- The application requires an active internet connection and n8n workflow.

## 🔮 Future Scope

- Direct Gmail inbox integration.
- Automatic email monitoring.
- Email history and analytics dashboard.
- Improved classification accuracy.

## 👩‍💻 Project

Developed as an academic and portfolio project.
