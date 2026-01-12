#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MueSu Pilates LINE Bot Server
Course Query Service
"""

from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import (
    MessageEvent, TextMessage, TextSendMessage
)
import json
import os
from datetime import datetime
import traceback

# Import course query module
from MueSuPilatesBot import MueSuPilatesBot

app = Flask(__name__)

# Config file path
CONFIG_FILE = 'line_bot_config.json'

# Global variables
line_bot_api = None
handler = None
bot = None

def load_config():
    """Load configuration file"""
    global line_bot_api, handler, bot
    
    if not os.path.exists(CONFIG_FILE):
        print(f"[ERROR] Config file {CONFIG_FILE} not found!")
        return False
    
    try:
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        channel_access_token = config.get('channel_access_token')
        channel_secret = config.get('channel_secret')
        
        if not channel_access_token or not channel_secret:
            print("[ERROR] LINE Bot configuration incomplete!")
            return False
        
        line_bot_api = LineBotApi(channel_access_token)
        handler = WebhookHandler(channel_secret)
        
        # Register message handler
        handler.add(MessageEvent, message=TextMessage)(handle_message)
        
        # Initialize course query bot
        bot = MueSuPilatesBot()
        
        print("[OK] LINE Bot configuration loaded")
        print("[OK] Course query bot initialized")
        return True
        
    except Exception as e:
        print(f"[ERROR] Failed to load config: {e}")
        traceback.print_exc()
        return False


@app.route("/callback", methods=['POST'])
def callback():
    """LINE Bot Webhook callback function"""
    if not line_bot_api or not handler:
        print("[ERROR] LINE Bot API or Handler not initialized")
        abort(500)
    
    # Get X-Line-Signature header value
    signature = request.headers['X-Line-Signature']
    
    # Get request body as text
    body = request.get_data(as_text=True)
    print(f"[INFO] Received webhook request")
    
    # Handle webhook body
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        print("[ERROR] Invalid signature. Please check channel secret")
        abort(400)
    except Exception as e:
        print(f"[ERROR] Error handling request: {e}")
        traceback.print_exc()
    
    return 'OK'


def handle_message(event):
    """Handle text messages"""
    user_message = event.message.text.strip()
    user_id = event.source.user_id
    
    print(f"[MSG] Received: {user_message} (from: {user_id})")
    
    try:
        # Handle commands
        if user_message == "#1" or "available" in user_message.lower() or "query" in user_message.lower():
            reply_message = handle_course_query()
        elif user_message == "help" or user_message == "?" or user_message.lower() == "commands":
            reply_message = create_help_message()
        else:
            reply_message = create_welcome_message()
        
        # Reply message
        line_bot_api.reply_message(
            event.reply_token,
            reply_message
        )
        
        print(f"[OK] Message replied")
        
    except Exception as e:
        print(f"[ERROR] Error handling message: {e}")
        traceback.print_exc()
        
        # Reply error message
        try:
            error_msg = TextSendMessage(text="Sorry, system error occurred. Please try again later.")
            line_bot_api.reply_message(event.reply_token, error_msg)
        except:
            pass


def handle_course_query():
    """Handle course query (#1 command)"""
    print("[INFO] Executing course query...")
    
    try:
        # Get available courses
        courses = bot.get_available_courses()
        
        if not courses:
            return TextSendMessage(text="No available courses at the moment. Please check back later.")
        
        # Group by teacher and date
        grouped_data = bot.group_by_teacher_and_date(courses)
        
        # Format output
        output = bot.format_output(grouped_data)
        
        print(f"[OK] Query completed, found {len(courses)} available courses")
        
        # Return as plain text message
        return TextSendMessage(text=output)
        
    except Exception as e:
        print(f"[ERROR] Course query failed: {e}")
        traceback.print_exc()
        return TextSendMessage(text=f"Query failed. Please try again later.\nError: {str(e)}")


def create_welcome_message():
    """Create welcome message"""
    welcome_text = """👋 Welcome to MueSu Pilates LINE Bot

📋 Available Commands:
#1 - Query available course slots

💡 Tips:
Send #1 or 'available' or 'query' to check courses

Teachers: Gina, Rita, Lia
Query Range: Today to next month's end"""
    
    return TextSendMessage(text=welcome_text)


def create_help_message():
    """Create help message"""
    return create_welcome_message()


@app.route("/", methods=['GET'])
def index():
    """Homepage"""
    return """
    <html>
    <head>
        <title>MueSu Pilates LINE Bot</title>
        <meta charset="utf-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #00B900; }
            .status { padding: 10px; background: #e8f5e9; border-left: 4px solid #00B900; margin: 20px 0; }
            .info { color: #666; line-height: 1.6; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 MueSu Pilates LINE Bot</h1>
            <div class="status">
                <strong>✅ Service Running</strong>
            </div>
            <div class="info">
                <p><strong>Features:</strong></p>
                <ul>
                    <li>#1 - Query available course slots</li>
                </ul>
                <p><strong>Query Range:</strong> From today to the last day of next month</p>
                <p><strong>Teachers:</strong> Gina, Rita, Lia</p>
            </div>
        </div>
    </body>
    </html>
    """


@app.route("/status", methods=['GET'])
def status():
    """Status check endpoint"""
    return {"status": "ok", "service": "MueSu Pilates LINE Bot"}


if __name__ == "__main__":
    print("=" * 60)
    print("🤖 MueSu Pilates LINE Bot Server")
    print("=" * 60)
    print()
    
    # Load configuration
    if not load_config():
        print("[ERROR] Configuration loading failed, cannot start service")
        input("Press Enter to exit...")
        exit(1)
    
    print()
    print("[INFO] Starting Flask server...")
    print("[INFO] Listening on port: 5000")
    print("[INFO] Webhook URL: http://localhost:5000/callback")
    print()
    print("[OK] Server started, waiting for LINE messages...")
    print("=" * 60)
    print()
    
    # Start Flask server
    app.run(host='0.0.0.0', port=5000, debug=False)
