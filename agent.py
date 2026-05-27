from openai import OpenAI
from ddgs import DDGS
from datetime import datetime
import json
import os

# =========================
# OPENROUTER CLIENT
# =========================

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="API KEY HERE"
)

# =========================
# MEMORY FILE
# =========================

MEMORY_FILE = "memory.json"

# Load old memory
if os.path.exists(MEMORY_FILE):

    with open(MEMORY_FILE, "r") as file:
        messages = json.load(file)

else:

    messages = [
        {
            "role": "system",
            "content": """
You are a powerful AI assistant.

Your name is JARVIS.

You are helpful, smart, and friendly.
"""
        }
    ]

# =========================
# START MESSAGE
# =========================
print("")
print("===================================")
print("        JARVIS AI STARTED")
print("===================================")
print("Type 'exit' to stop\n")

# =========================
# WEBSITE DATABASE
# =========================

websites = {
    # --- Existing Websites ---
    "youtube": "https://youtube.com",
    "wikipedia": "https://wikipedia.org",
    "instagram": "https://instagram.com",
    "whatsapp": "https://web.whatsapp.com",
    "facebook": "https://facebook.com",
    "google": "https://google.com",
    "x": "https://x.com",
    "twitter": "https://x.com",
    "fast": "https://fast.com",
    "fast.com": "https://fast.com",
    "chatgpt": "https://chat.openai.com",
    "perplexity": "https://perplexity.ai",
    "spotify": "https://spotify.com",  # URL corrected to official domain
    "amazon": "https://amazon.in",
    "linkedin": "https://linkedin.com",
    "netflix": "https://netflix.com",

    # --- Search & Tech Giants (17-20) ---
    "bing": "https://bing.com",
    "yahoo": "https://yahoo.com",
    "duckduckgo": "https://duckduckgo.com",
    "apple": "https://apple.com",

    # --- AI & Productivity Tools (21-35) ---
    "claude": "https://claude.ai",
    "gemini": "https://gemini.google.com",
    "canva": "https://canva.com",
    "notion": "https://notion.so",
    "github": "https://github.com",
    "gitlab": "https://gitlab.com",
    "stackoverflow": "https://stackoverflow.com",
    "figma": "https://figma.com",
    "trello": "https://trello.com",
    "slack": "https://slack.com",
    "zoom": "https://zoom.us",
    "drive": "https://drive.google.com",
    "dropbox": "https://dropbox.com",
    "fiverr": "https://fiverr.com",
    "upwork": "https://upwork.com",

    # --- Social Media & Discussion (36-45) ---
    "reddit": "https://reddit.com",
    "pinterest": "https://pinterest.com",
    "quora": "https://quora.com",
    "tumblr": "https://tumblr.com",
    "discord": "https://discord.com",
    "twitch": "https://twitch.tv",
    "telegram": "https://telegram.org",
    "medium": "https://medium.com",
    "threads": "https://threads.net",
    "snapchat": "https://snapchat.com",

    # --- Entertainment & Streaming (46-55) ---
    "hotstar": "https://hotstar.com",
    "jiocinema": "https://jiocinema.com",
    "primevideo": "https://primevideo.com",
    "sonyliv": "https://sonyliv.com",
    "zee5": "https://zee5.com",
    "imdb": "https://imdb.com",
    "crunchyroll": "https://crunchyroll.com",
    "bookmyshow": "https://bookmyshow.com",
    "cricbuzz": "https://cricbuzz.com",
    "voot": "https://voot.com",

    # --- E-Commerce & Shopping (56-65) ---
    "flipkart": "https://flipkart.com",
    "myntra": "https://myntra.com",
    "meesho": "https://meesho.com",
    "ajio": "https://ajio.com",
    "ebay": "https://ebay.com",
    "aliexpress": "https://aliexpress.com",
    "nykaa": "https://nykaa.com",
    "blinkit": "https://blinkit.com",
    "swiggy": "https://swiggy.com",
    "zomato": "https://zomato.com",

    # --- Education & Learning (66-75) ---
    "coursera": "https://coursera.org",
    "udemy": "https://udemy.com",
    "edx": "https://edx.org",
    "khanacademy": "https://khanacademy.org",
    "w3schools": "https://w3schools.com",
    "geeksforgeeks": "https://geeksforgeeks.org",
    "leetcode": "https://leetcode.com",
    "duolingo": "https://duolingo.com",
    "unacademy": "https://unacademy.com",
    "byjus": "https://byjus.com",

    # --- News & Information (76-85) ---
    "ndtv": "https://ndtv.com",
    "indiatimes": "https://indiatimes.com",
    "aajtak": "https://aajtak.in",
    "bbc": "https://bbc.com",
    "cnn": "https://cnn.com",
    "reuters": "https://reuters.com",
    "forbes": "https://forbes.com",
    "bloomberg": "https://bloomberg.com",
    "moneycontrol": "https://moneycontrol.com",
    "economictimes": "https://economictimes.indiatimes.com",

    # --- Travel & Booking (86-93) ---
    "irctc": "https://irctc.co.in",
    "makemytrip": "https://makemytrip.com",
    "goibibo": "https://goibibo.com",
    "yatra": "https://yatra.com",
    "booking": "https://booking.com",
    "agoda": "https://agoda.com",
    "airbnb": "https://airbnb.com",
    "uber": "https://uber.com",

    # --- Government & Finance Utilities (94-100) ---
    "uidai": "https://uidai.gov.in",
    "incometax": "https://incometax.gov.in",
    "digilocker": "https://digilocker.gov.in",
    "paytm": "https://paytm.com",
    "phonepe": "https://phonepe.com",
    "zerodha": "https://zerodha.com",
    "groww": "https://groww.in"
}

# =========================
# MAIN LOOP
# =========================

while True:

    user_input = input("You: ")

    # =========================
    # EXIT
    # =========================

    if user_input.lower() == "exit":

        print("Memory saved.")
        break

    # =========================
    # TIME TOOL
    # =========================

    if "time" in user_input.lower() or "date" in user_input.lower():

        current_time = datetime.now()

        print("\nNova:", current_time)
        print()

        continue

    # =========================
    # INTERNET SEARCH TOOL
    # =========================

    if "search" in user_input.lower():

        print("\nSearching internet...\n")

        with DDGS() as ddgs:

            results = ddgs.text(user_input, max_results=5)

            for r in results:

                print("-", r["title"])

        print()

        continue

    # =========================
    # SMART TOOL DETECTION
    # =========================

    open_words = ["open", "launch", "start"]

    if any(word in user_input.lower() for word in open_words):

        # =========================
        # AI TOOL SELECTOR
        # =========================

        tool_check = client.chat.completions.create(

            model="deepseek/deepseek-chat",

            messages=[
                {
                    "role": "system",
                    "content": """
You are an AI tool selector.

If the user wants to open something,
reply ONLY like this:

open_appname

Examples:
open_youtube
open_google
open_chatgpt
open_instagram
open_whatsapp
open_spotify
open_perplexity
open_x
open_fast

If no tool needed:
reply only:
none
"""
                },

                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        tool = tool_check.choices[0].message.content.strip().lower()

        # =========================
        # TOOL DEBUG
        # =========================

        if tool != "none":

            print("Selected Tool:", tool)

        # =========================
        # UNIVERSAL OPEN TOOL
        # =========================

        if tool.startswith("open_"):

            app_name = tool.replace("open_", "").strip().lower()

            print(f"Opening {app_name}...\n")

            if app_name in websites:

                os.system(f"start {websites[app_name]}")

            else:

                os.system(f"start {app_name}")

            continue

    # =========================
    # NORMAL AI CHAT
    # =========================

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    response = client.chat.completions.create(

        model="deepseek/deepseek-chat",

        messages=messages
    )

    ai_reply = response.choices[0].message.content

    print("\nNova:", ai_reply)
    print()

    messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    # =========================
    # SAVE MEMORY
    # =========================

    with open(MEMORY_FILE, "w") as file:

        json.dump(messages, file, indent=4)