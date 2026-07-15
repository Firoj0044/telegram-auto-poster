# ================================
# Telegram Auto Poster Config
# ================================

import os

# Telegram Bot Token — Railway env variable অথবা directly দাও
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8780130430:AAGOqgP9FVCrwCLg4H3uTPNTif5h8Zt_PvM")

# তোমার Telegram Channel ID বা username
CHANNEL_ID = os.environ.get("CHANNEL_ID", "@FirojBotStore")

# ===== তোমার Products =====
PRODUCTS = [
    {
        "name": "Telegram Subscription Bot",
        "description": "bKash/Nagad payment support with admin panel and auto activation",
        "price": "$15",
        "link": "https://payhip.com/b/zePHS",
        "emoji": "🤖"
    },
    {
        "name": "Discord Server Management Bot",
        "description": "ban, kick, mute, ticket system, auto role, welcome messages",
        "price": "$20",
        "link": "https://payhip.com/b/MKTIR",
        "emoji": "🎮"
    },
    {
        "name": "Telegram AI Chatbot",
        "description": "ChatGPT powered bot with conversation history and daily limits",
        "price": "$30",
        "link": "https://payhip.com/b/hP6OH",
        "emoji": "🧠"
    },
    {
        "name": "WhatsApp Auto Reply Bot",
        "description": "Keyword-based auto reply with scheduled messages",
        "price": "$20",
        "link": "https://payhip.com/b/N2uHM",
        "emoji": "💬"
    },
    {
        "name": "Telegram Group Management Bot",
        "description": "Anti-spam, captcha verification, keyword & link filter",
        "price": "$15",
        "link": "https://payhip.com/b/",
        "emoji": "🛡️"
    },
    {
        "name": "Email Extractor Tool",
        "description": "Extract emails from any website, export to CSV/Excel",
        "price": "$20",
        "link": "https://payhip.com/b/KGcNT",
        "emoji": "📧"
    },
    {
        "name": "Ollama Local AI Chatbot",
        "description": "100% local AI chatbot, no internet required, multiple models",
        "price": "$25",
        "link": "https://payhip.com/b/oC9Wy",
        "emoji": "🦙"
    },
    {
        "name": "FastAPI AI Chatbot API",
        "description": "REST API with Swagger docs, Ollama + OpenAI support, streaming",
        "price": "$30",
        "link": "https://payhip.com/b/rMlox",
        "emoji": "⚡"
    },
]

# ===== Portfolio & Store Links =====
PORTFOLIO_LINK = "https://firoj0044.github.io/portfolio-website"
STORE_LINK = "https://payhip.com/mdfirojkhon"
FIVERR_LINK = "https://www.fiverr.com/mdfirojkhon"
FREE_TOOLS_LINK = "https://firoj0044.github.io/free-tools-website"
GITHUB_LINK = "https://github.com/Firoj0044"

# ===== Schedule Settings =====
# কখন কখন post করবে (24-hour format)
POST_TIMES = [
    "09:00",   # সকাল ৯টা
    "13:00",   # দুপুর ১টা
    "19:00",   # সন্ধ্যা ৭টা
]

# ===== Post Settings =====
# কতদিন পর একই product আবার post করবে
REPEAT_AFTER_DAYS = 3

# Promotional hashtags
HASHTAGS = """
#Python #Bot #Telegram #Discord #WebScraping #AI #ChatGPT #Freelancing #Bangladesh #Coding #Developer #Automation #Programming #TechBD
"""
