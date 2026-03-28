# Hermes Telegram Bot Webhook Handler

A simple Flask application that handles Telegram webhook messages for Hermes Agent.

## Quick Deploy to Render (Free)

1. Go to https://render.com and sign up/login
2. Click "New" > "Web Service"
3. Connect your GitHub repository (or use the code directly)
4. Set the following:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Add environment variables:
   - BOT_TOKEN: Your Telegram bot token
   - CHAT_ID: Your chat ID
6. Deploy!

## Set Webhook

After deployment, set the webhook by visiting:
`https://your-app.onrender.com/set_webhook?url=https://your-app.onrender.com/webhook`

## Local Testing

```bash
pip install -r requirements.txt
python app.py
```

Then use ngrok to expose locally:
```bash
ngrok http 5000
# Set webhook to: https://xxx.ngrok.io/webhook
```
