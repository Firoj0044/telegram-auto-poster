"""
Telegram Auto Poster
=====================
Automatically posts your products to Telegram channel
on a scheduled basis.

Features:
- Auto post products, store, portfolio, free tools
- Smart rotation — same product not repeated too soon
- Multiple post templates
- Scheduled posting (9am, 1pm, 7pm)
- Post history tracking

Usage:
    python main.py          # Show menu
    python main.py run      # Start auto posting
    python main.py post     # Send one post now
    python main.py test     # Send test post
"""

import sys
import asyncio
from colorama import Fore, Style, init
from config import BOT_TOKEN, CHANNEL_ID, POST_TIMES, PRODUCTS

init(autoreset=True)


def show_banner():
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"   TELEGRAM AUTO POSTER")
    print(f"   Automatically post your products!")
    print(f"{'='*50}{Style.RESET_ALL}\n")


def show_config():
    """Current config দেখায়"""
    print(f"{Fore.YELLOW}Current Config:{Style.RESET_ALL}")
    print(f"  Channel: {CHANNEL_ID}")
    print(f"  Products: {len(PRODUCTS)} products")
    print(f"  Post times: {', '.join(POST_TIMES)}")
    print(f"  Bot: {'✅ Configured' if BOT_TOKEN != 'YOUR_BOT_TOKEN_HERE' else '❌ Not configured'}\n")


def show_menu():
    show_banner()
    show_config()
    print("  What do you want to do?")
    print("  1. Start auto posting (scheduled)")
    print("  2. Send one post now")
    print("  3. Send test post")
    print("  4. Show post history")
    print("  5. Exit\n")


async def main_async():
    from poster import make_and_send_post, send_test_post

    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "run":
            from scheduler import run_scheduler
            run_scheduler()
        elif cmd == "post":
            await make_and_send_post()
        elif cmd == "test":
            await send_test_post()
        return

    # Interactive menu
    show_menu()
    choice = input(f"{Fore.CYAN}  Choice (1-5): {Style.RESET_ALL}").strip()

    if choice == "1":
        from scheduler import run_scheduler
        run_scheduler()
    elif choice == "2":
        print(f"\n{Fore.YELLOW}Sending post...{Style.RESET_ALL}")
        await make_and_send_post()
    elif choice == "3":
        print(f"\n{Fore.YELLOW}Sending test post...{Style.RESET_ALL}")
        await send_test_post()
    elif choice == "4":
        import json, os
        if os.path.exists("posted_history.json"):
            with open("posted_history.json") as f:
                history = json.load(f)
            print(f"\n{Fore.CYAN}Post History:{Style.RESET_ALL}")
            for product, date in history.get("products", {}).items():
                print(f"  • {product}: {date}")
        else:
            print(f"{Fore.YELLOW}No history yet.{Style.RESET_ALL}")
    elif choice == "5":
        print(f"{Fore.CYAN}Goodbye! 👋{Style.RESET_ALL}")


def main():
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
