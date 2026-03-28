from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Configuration
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8752792166:AAGW6O9zoGNcIp3hBc3dc1O09JBM7zKiPBg")
CHAT_ID = os.environ.get("CHAT_ID", "1238937012")
HERMES_API_URL = os.environ.get("HERMES_API_URL", "")  # Will be set to forward to Hermes

def send_telegram_message(chat_id, text):
    """Send a message via Telegram Bot API"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": chat_id, "text": text, "parse_mode": "Markdown"}
    response = requests.post(url, json=payload)
    return response.json()

def get_ai_response(message_text, user_name):
    """Get AI response - either forward to Hermes or use direct API"""
    # For now, use a simple echo/response system
    # This can be enhanced to call Hermes API or other AI services
    
    message_lower = message_text.lower().strip()
    
    # Handle commands
    if message_lower == "/start":
        return f"""👋 Hello {user_name}!

I'm Hermes Agent, your personal AI assistant.

*Commands:*
/start - Show this welcome message
/help - Get help
/status - Check your scheduled jobs
/briefing - Get a quick briefing now
/chat - Chat with me

Send any message and I'll respond!"""
    
    elif message_lower == "/help":
        return """🤖 *Hermes Agent Bot Help*

*Available Commands:*
/start - Start/restart the bot
/help - Show this help
/status - Check scheduled jobs
/briefing - Get daily briefing now
/chat - Chat mode

*Features:*
• Daily AI & NSE briefings at 6 AM IST
• Real-time chat responses
• Task scheduling

Send any message to chat with me!"""
    
    elif message_lower == "/status":
        return """📊 *Scheduled Jobs Status*

✅ Daily AI & NSE Briefing
   Schedule: Every day at 6:00 AM IST
   Status: Active
   Delivery: Telegram

Your next briefing will arrive tomorrow at 6 AM IST."""
    
    elif message_lower == "/briefing":
        # Could trigger the briefing job
        return "📰 Fetching latest briefing... This feature requires Hermes to be active. Try again during scheduled time (6 AM IST)."
    
    elif message_lower in ["hi", "hello", "hey"]:
        return f"👋 Hi {user_name}! How can I help you today?"
    
    elif message_lower in ["how are you", "how r u"]:
        return "I'm doing great! Ready to help you with anything. What's on your mind?"
    
    elif "thank" in message_lower:
        return "You're welcome! 😊 Let me know if you need anything else."
    
    else:
        # For other messages, acknowledge and offer help
        return f"Got your message: "{message_text}"

I'm your Hermes Agent assistant. I can:
• Give you daily AI & NSE briefings
• Answer questions
• Help with tasks

What would you like to know?"

@app.route("/", methods=["GET"])
def index():
    return "Hermes Telegram Bot is running! 🤖"

@app.route("/webhook", methods=["POST"])
def webhook():
    """Handle incoming Telegram webhook updates"""
    try:
        data = request.json
        
        if "message" in data:
            message = data["message"]
            chat_id = message.get("chat", {}).get("id")
            user_name = message.get("from", {}).get("first_name", "User")
            text = message.get("text", "")
            
            # Only respond to our user
            if str(chat_id) == CHAT_ID and text:
                # Get AI response
                response_text = get_ai_response(text, user_name)
                
                # Send response
                send_telegram_message(chat_id, response_text)
                
                return jsonify({"status": "ok", "response_sent": True})
        
        return jsonify({"status": "ok", "response_sent": False})
    
    except Exception as e:
        print(f"Error processing webhook: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/set_webhook", methods=["GET"])
def set_webhook():
    """Set the webhook URL for the bot"""
    webhook_url = request.args.get("url")
    if not webhook_url:
        return "Please provide webhook URL as ?url= parameter", 400
    
    # Set webhook
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook"
    payload = {"url": webhook_url}
    response = requests.post(url, json=payload)
    
    return jsonify(response.json())

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
