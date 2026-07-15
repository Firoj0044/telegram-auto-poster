"""
Post Templates
---------------
বিভিন্ন ধরনের post templates।
"""

import random
from config import PORTFOLIO_LINK, STORE_LINK, FIVERR_LINK, HASHTAGS


def get_product_post(product: dict) -> str:
    """Single product promotional post"""
    templates = [
        f"""
{product['emoji']} **{product['name']}**

✅ {product['description']}

💰 Price: {product['price']} only!

📦 What you get:
✔ Full source code
✔ Setup instructions
✔ README documentation

👉 Buy now: {product['link']}

🔗 More products: {STORE_LINK}
{HASHTAGS}""",

        f"""
🔥 **{product['name']}** — {product['price']}

{product['emoji']} {product['description']}

✅ Full Python source code
✅ Step-by-step setup guide
✅ Works out of the box

💳 Buy here: {product['link']}

💼 Hire me on Fiverr: {FIVERR_LINK}
{HASHTAGS}""",

        f"""
💡 Need **{product['name']}**?

{product['description']}

{product['emoji']} Only {product['price']}!

👉 {product['link']}

📁 See all my products: {STORE_LINK}
{HASHTAGS}"""
    ]
    return random.choice(templates).strip()


def get_store_post() -> str:
    """Full store promotional post"""
    return f"""
🛒 **My Digital Product Store**

I sell Python bots and automation tools!

🤖 Telegram Subscription Bot — $15
🎮 Discord Server Bot — $20
🧠 Telegram AI Chatbot — $30
💬 WhatsApp Auto Reply Bot — $20
🛡️ Telegram Group Management Bot — $15
📧 Email Extractor Tool — $20
🦙 Ollama Local AI Chatbot — $25
⚡ FastAPI AI Chatbot API — $30

💻 All include full Python source code!

👉 Visit my store: {STORE_LINK}

💼 Custom work? Hire me: {FIVERR_LINK}
{HASHTAGS}""".strip()


def get_portfolio_post() -> str:
    """Portfolio promotional post"""
    return f"""
👨‍💻 **Python Developer & AI Engineer**

I build:
🤖 Telegram & Discord Bots
🕷️ Web Scrapers
🧠 AI Chatbots (ChatGPT, Ollama)
⚡ FastAPI Backends
🔧 Python Automation Scripts

📂 See my work: {PORTFOLIO_LINK}
🛒 Buy my tools: {STORE_LINK}
💼 Hire me: {FIVERR_LINK}
{HASHTAGS}""".strip()


def get_free_tools_post() -> str:
    """Free tools website promotional post"""
    from config import FREE_TOOLS_LINK
    return f"""
🔥 **8 Free Online Tools — No Signup!**

✅ QR Code Generator
✅ Password Generator
✅ Word Counter
✅ Age Calculator
✅ BMI Calculator
✅ Color Picker
✅ JSON Formatter
✅ Base64 Encoder

All FREE, no registration needed!

👉 {FREE_TOOLS_LINK}

Made by: {PORTFOLIO_LINK}
{HASHTAGS}""".strip()


def get_motivational_post() -> str:
    """Motivational/tips post"""
    tips = [
        f"""
💡 **Freelancing Tip of the Day**

Want to earn money online from Bangladesh?

Start with these steps:
1️⃣ Learn Python basics
2️⃣ Build 2-3 projects
3️⃣ Create Fiverr/Upwork profile
4️⃣ Apply to jobs daily
5️⃣ Be patient — results take time!

My journey: I built 10+ Python projects and now sell them online!

👉 See my portfolio: {PORTFOLIO_LINK}
{HASHTAGS}""",

        f"""
🚀 **Python + AI = Income Online**

Top skills for 2026:
🤖 Telegram Bot Development
🧠 AI/ChatGPT Integration
🕷️ Web Scraping
⚡ FastAPI Development

All learnable in 1-3 months!

💻 See what I built: {PORTFOLIO_LINK}
🛒 Buy my projects: {STORE_LINK}
{HASHTAGS}"""
    ]
    return random.choice(tips).strip()
