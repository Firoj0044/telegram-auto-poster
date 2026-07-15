"""
Scheduler
----------
নির্দিষ্ট সময়ে automatically post করে।
"""

import asyncio
import schedule
import time
import threading
from datetime import datetime
from colorama import Fore, Style, init
from config import POST_TIMES
from poster import make_and_send_post

init(autoreset=True)


def run_async_post():
    """Async post function কে sync এ run করে"""
    try:
        asyncio.run(make_and_send_post())
    except Exception as e:
        print(f"{Fore.RED}Scheduler error: {e}{Style.RESET_ALL}")


def setup_schedule():
    """Schedule setup করে"""
    print(f"{Fore.CYAN}Setting up schedule...{Style.RESET_ALL}")

    for post_time in POST_TIMES:
        schedule.every().day.at(post_time).do(run_async_post)
        print(f"{Fore.GREEN}✅ Scheduled: {post_time}{Style.RESET_ALL}")

    print(f"\n{Fore.CYAN}Next post times:{Style.RESET_ALL}")
    for job in schedule.jobs:
        print(f"  • {job.next_run}")


def run_scheduler():
    """Scheduler চালায়"""
    setup_schedule()

    print(f"\n{Fore.GREEN}🚀 Auto Poster running! Press Ctrl+C to stop.{Style.RESET_ALL}\n")

    while True:
        schedule.run_pending()
        time.sleep(30)  # 30 seconds এ একবার check করে


def show_next_posts():
    """পরবর্তী scheduled posts দেখায়"""
    setup_schedule()
    print(f"\n{Fore.CYAN}Scheduled post times:{Style.RESET_ALL}")
    for i, post_time in enumerate(POST_TIMES, 1):
        print(f"  {i}. {post_time}")
