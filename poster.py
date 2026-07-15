"""
Telegram Poster
----------------
Telegram channel এ posts পাঠায়।
"""

import asyncio
import json
import os
import random
from datetime import datetime, date
from telegram import Bot
from telegram.constants import ParseMode
from colorama import Fore, Style, init
from config import BOT_TOKEN, CHANNEL_ID, PRODUCTS, REPEAT_AFTER_DAYS
from templates import (
    get_product_post, get_store_post,
    get_portfolio_post, get_free_tools_post,
    get_motivational_post
)

init(autoreset=True)

POSTED_FILE = "posted_history.json"


def load_history() -> dict:
    """Post history load করে"""
    if os.path.exists(POSTED_FILE):
        with open(POSTED_FILE, "r") as f:
            return json.load(f)
    return {"products": {}, "last_store": None, "last_portfolio": None}


def save_history(history: dict):
    """Post history save করে"""
    with open(POSTED_FILE, "w") as f:
        json.dump(history, f, indent=2)


def get_next_product(history: dict) -> dict | None:
    """পরবর্তী product যেটা post করা হয়নি বা অনেকদিন হয়েছে"""
    today = str(date.today())
    candidates = []

    for product in PRODUCTS:
        name = product["name"]
        last_posted = history["products"].get(name)

        if last_posted is None:
            candidates.insert(0, product)  # কখনো post হয়নি — priority
        else:
            last_date = datetime.strptime(last_posted, "%Y-%m-%d").date()
            days_ago = (date.today() - last_date).days
            if days_ago >= REPEAT_AFTER_DAYS:
                candidates.append(product)

    return random.choice(candidates) if candidates else PRODUCTS[0]


def get_post_type() -> str:
    """কোন ধরনের post করবে decide করে"""
    history = load_history()
    today = str(date.today())

    # Post type rotation
    weights = {
        "product": 50,      # 50% chance
        "store": 15,        # 15% chance
        "portfolio": 15,    # 15% chance
        "free_tools": 10,   # 10% chance
        "motivational": 10  # 10% chance
    }

    post_types = list(weights.keys())
    post_weights = list(weights.values())

    return random.choices(post_types, weights=post_weights)[0]


async def send_post(post_text: str) -> bool:
    """Telegram channel এ post পাঠায়"""
    try:
        bot = Bot(token=BOT_TOKEN)
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=post_text,
            parse_mode=ParseMode.MARKDOWN,
            disable_web_page_preview=False
        )
        return True
    except Exception as e:
        print(f"{Fore.RED}❌ Telegram error: {e}{Style.RESET_ALL}")
        # Try without markdown
        try:
            bot = Bot(token=BOT_TOKEN)
            # Remove markdown formatting
            clean_text = post_text.replace("**", "").replace("*", "")
            await bot.send_message(
                chat_id=CHANNEL_ID,
                text=clean_text,
                disable_web_page_preview=False
            )
            return True
        except Exception as e2:
            print(f"{Fore.RED}❌ Failed: {e2}{Style.RESET_ALL}")
            return False


async def make_and_send_post() -> bool:
    """Post তৈরি করে এবং পাঠায়"""
    history = load_history()
    post_type = get_post_type()

    print(f"{Fore.CYAN}Post type: {post_type}{Style.RESET_ALL}")

    if post_type == "product":
        product = get_next_product(history)
        post_text = get_product_post(product)
        print(f"{Fore.YELLOW}Product: {product['name']}{Style.RESET_ALL}")
    elif post_type == "store":
        post_text = get_store_post()
    elif post_type == "portfolio":
        post_text = get_portfolio_post()
    elif post_type == "free_tools":
        post_text = get_free_tools_post()
    else:
        post_text = get_motivational_post()

    print(f"\n{Fore.CYAN}Post preview:{Style.RESET_ALL}")
    print(post_text[:200] + "..." if len(post_text) > 200 else post_text)
    print()

    success = await send_post(post_text)

    if success:
        # History update করো
        if post_type == "product":
            history["products"][product["name"]] = str(date.today())
        elif post_type == "store":
            history["last_store"] = str(date.today())
        elif post_type == "portfolio":
            history["last_portfolio"] = str(date.today())

        save_history(history)
        print(f"{Fore.GREEN}✅ Post sent successfully!{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ Post failed!{Style.RESET_ALL}")

    return success


async def send_test_post():
    """Test post পাঠায়"""
    test_text = """
🧪 **Test Post**

This is a test post from the Telegram Auto Poster bot!

If you see this, the bot is working correctly. ✅

🤖 Auto Poster is active and ready to post your products!
""".strip()

    bot = Bot(token=BOT_TOKEN)
    try:
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=test_text,
            parse_mode=ParseMode.MARKDOWN
        )
        print(f"{Fore.GREEN}✅ Test post sent!{Style.RESET_ALL}")
        return True
    except Exception as e:
        print(f"{Fore.RED}❌ Test failed: {e}{Style.RESET_ALL}")
        return False
