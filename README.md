# Telegram Auto Poster

Automatically posts your products and portfolio to a Telegram channel on a schedule. No manual work needed!

---

## Features

- Auto posts products, store, portfolio, free tools, and tips
- Smart rotation — avoids repeating the same product too soon
- Multiple post templates — random variety
- Scheduled posting (configurable times)
- Post history tracking
- Easy configuration via config.py

---

## Setup

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Create a Telegram Bot**
- Search @BotFather → /newbot → copy token

**3. Create a Telegram Channel**
- Create a channel in Telegram
- Add your bot as admin with "Post Messages" permission
- Get channel username (e.g. @MyChannel)

**4. Configure**

Edit `config.py`:
```python
BOT_TOKEN  = "YOUR_BOT_TOKEN"
CHANNEL_ID = "@YourChannel"
```

**5. Run**
```bash
python main.py          # Interactive menu
python main.py run      # Start auto scheduler
python main.py post     # Send one post now
python main.py test     # Send test post
```

---

## Post Schedule

Default post times (edit in config.py):
- 09:00 AM
- 01:00 PM
- 07:00 PM

---

## Post Types

| Type | Frequency | Description |
|---|---|---|
| Product | 50% | Individual product promotion |
| Store | 15% | Full store link |
| Portfolio | 15% | Portfolio showcase |
| Free Tools | 10% | Free tools website |
| Motivational | 10% | Tips and motivation |

---

## License

MIT License — free to use and modify.
