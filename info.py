from os import environ

# ── Bot Credentials ───────────────────────────────────────────
SESSION   = environ.get("SESSION", "PaymentBot")
API_ID    = int(environ.get("API_ID", ""))
API_HASH  = environ.get("API_HASH", "")
BOT_TOKEN = environ.get("BOT_TOKEN", "")

# ── Admin & Channels ──────────────────────────────────────────
OWNER_ID     = int(environ.get("OWNER_ID", "949657126"))
ADMIN_IDS    = list(map(int, environ.get("ADMIN_IDS", "949657126").split()))
LOGS_CHANNEL = int(environ.get("LOGS_CHANNEL", "-1003703572230"))
ADMIN_GROUP  = int(environ.get("ADMIN_GROUP", "-1002077293491"))

# ── Links & Usernames ─────────────────────────────────────────
OWNER_USERNAME  = environ.get("OWNER_USERNAME", "@Mladminbot")
SUPPORT_GROUP   = environ.get("SUPPORT_GROUP", "@ML_FILES")
UPDATES_CHANNEL = environ.get("UPDATES_CHANNEL", "@Movie_loverzz")

# ── ML Files premium channels ─────────────────────────────────
# After an ML Files receipt the bot sends one invite link per
# channel below. Each link is single-use (member_limit=1) and
# expires after ML_CHANNEL_LINK_EXPIRY_HOURS whether the user
# joins or not. The bot must be an admin (invite permission) in
# all three channels. IDs can be overridden from hosting config.
ML_FILES_CHANNELS = [
    ("OTT Møvies & Web sëries",
     int(environ.get("ML_CHANNEL_OTT_ID", "-1002549330105"))),
    ("Telugu Dubbed Movies",
     int(environ.get("ML_CHANNEL_TELUGU_DUBBED_ID", "-1001956943433"))),
    ("Häll Prints channel",
     int(environ.get("ML_CHANNEL_HALL_PRINTS_ID", "-1002526251252"))),
]
ML_CHANNEL_LINK_EXPIRY_HOURS = 12
# Plans that include ML Files access get the channel links.
ML_FILES_BOT_KEYS = ("ml_files", "all_bots")

# ── UPI Payment ───────────────────────────────────────────────
UPI_ID   = environ.get("UPI_ID", "movieloverz11220@okaxis")
UPI_NAME = environ.get("UPI_NAME", "Sree")

# ── Optional ──────────────────────────────────────────────────
BANNER_IMAGE      = environ.get("BANNER_IMAGE", "https://i.ibb.co/Nn79HCNL/photo-2026-04-08-15-43-37-7626414616796463132.jpg")
PAYMENT_IMAGE     = environ.get("PAYMENT_IMAGE", "https://i.ibb.co/1Jwjr3fR/image.jpg")
PROMO_ENABLED     = environ.get("PROMO_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on")
MONGO_URL         = environ.get("MONGO_URL", "mongodb+srv://johnwick:NO5VzwVgSrJ9KBtC@cluster0.5iie9.mongodb.net/?retryWrites=true&w=majority&appName=Cluster")
PORT              = int(environ.get("PORT", "8080"))
QR_EXPIRY_SECONDS = 300   # 5 minutes

# ── Heroku detection ─────────────────────────────────────────
import os
ON_HEROKU = "DYNO" in os.environ
APP_NAME  = os.environ.get("APP_NAME", "payment-bott")
PING_INTERVAL = int(os.environ.get("PING_INTERVAL", "1200"))

# ── Your Bots & Plans ─────────────────────────────────────────
BOTS = {
    "cinephiles_mawa": {
        "name": "🎬 Cinephiles + MawaMovies",
        "username": "@CinephilesRobot",
        "usernames": ["@CinephilesRobot", "@Mawamoviesbot"],
        "description": (
            "<b>🎬 Cinephiles + MawaMovies Bot — COMBO VIP</b>\n\n"
            "<b>🍿🔥 GET THE BEST OF BOTH WORLDS!</b>\n\n"
            "<b>✨ PREMIUM BENEFITS:</b>\n"
            "<blockquote><b>💎 CINEPHILES: HD &amp; LATEST TOLLYWOOD + HOLLYWOOD\n"
            "💎 MAWA MOVIES: EXCLUSIVE ALL REGIONAL CONTENT\n"
            "💎 ZERO ADS &amp; LIGHTNING FAST ACCESS\n"
            "💎 EARLY DROPS &amp; NEW RELEASES</b></blockquote>\n\n"
            "<b>👇 SELECT YOUR PREMIUM PLAN BELOW:</b>"
        ),
        "plans": {
            "1m":  {"label": "1 Month",  "price": 25,  "days": 30},
            "2m":  {"label": "2 Months", "price": 50,  "days": 60},
            "3m":  {"label": "3 Months", "price": 75,  "days": 90},
            "6m":  {"label": "6 Months", "price": 150, "days": 180},
            "12m": {"label": "1 Year",   "price": 300, "days": 365},
        },
    },
    "ml_files": {
        "name": "🎞️ ML_Files 3.0 (DVD + HD)",
        "username": "@ML_FILES_ROBOT",
        "usernames": ["@ML_FILES_ROBOT"],
        "description": (
            "<b>🎞️ ML_Files 3.0 — DVD + HD VIP SUBSCRIPTION</b>\n\n"
            "<b>📀 CRYSTAL CLEAR QUALITY. EVERY TIME.</b>\n\n"
            "<b>✨ PREMIUM BENEFITS:</b>\n"
            "<blockquote><b>💎 DVD &amp; HD QUALITY FILES\n"
            "💎 MASSIVE LIBRARY — ALL GENRES\n"
            "💎 SUPER FAST DOWNLOADS\n"
            "💎 EXCLUSIVE CONTENT DROPS</b></blockquote>\n\n"
            "<b>👇 SELECT YOUR PREMIUM PLAN BELOW:</b>"
        ),
        "plans": {
            "1m":  {"label": "1 Month",  "price": 25,  "days": 30},
            "2m":  {"label": "2 Months", "price": 50,  "days": 60},
            "3m":  {"label": "3 Months", "price": 75,  "days": 90},
            "6m":  {"label": "6 Months", "price": 150, "days": 180},
            "12m": {"label": "1 Year",   "price": 300, "days": 365},
        },
    },
    "file2link_v1": {
        "name": "🔗 File to Link Bot",
        "username": "@Mlfiletolinkbot",
        "usernames": ["@Mlfiletolinkbot"],
        "description": (
            "<b>🔗 File to Link Bot — VIP SUBSCRIPTION</b>\n\n"
            "<b>⚡ UPLOAD ANY FILE. GET A DIRECT LINK INSTANTLY!</b>\n\n"
            "<b>✨ PREMIUM BENEFITS:</b>\n"
            "<blockquote><b>💎 UNLIMITED FILE UPLOADS\n"
            "💎 NO SIZE LIMIT\n"
            "💎 PERMANENT SHAREABLE LINKS\n"
            "💎 BLAZING FAST SERVERS</b></blockquote>\n\n"
            "<b>👇 SELECT YOUR PREMIUM PLAN BELOW:</b>"
        ),
        "plans": {
            "1m":  {"label": "1 Month",  "price": 25,  "days": 30},
            "2m":  {"label": "2 Months", "price": 50,  "days": 60},
            "3m":  {"label": "3 Months", "price": 75,  "days": 90},
            "6m":  {"label": "6 Months", "price": 150, "days": 180},
            "12m": {"label": "1 Year",   "price": 300, "days": 365},
        },
    },
    "file2link_v2": {
        "name": "🔗 File 2 Link Bot 2.0",
        "username": "@ML_File2Link_Bot",
        "usernames": ["@ML_File2Link_Bot"],
        "description": (
            "<b>🔗 File 2 Link Bot 2.0 — VIP SUBSCRIPTION</b>\n\n"
            "<b>🚀 THE UPGRADED LINK GENERATOR IS HERE!</b>\n\n"
            "<b>✨ PREMIUM BENEFITS:</b>\n"
            "<blockquote><b>💎 FASTER THAN EVER — 2.0 ENGINE\n"
            "💎 BULK FILE SUPPORT\n"
            "💎 CUSTOM LINK MANAGEMENT\n"
            "💎 PRIORITY ACCESS &amp; UPTIME</b></blockquote>\n\n"
            "<b>👇 SELECT YOUR PREMIUM PLAN BELOW:</b>"
        ),
        "plans": {
            "1m":  {"label": "1 Month",  "price": 25,  "days": 30},
            "2m":  {"label": "2 Months", "price": 50,  "days": 60},
            "3m":  {"label": "3 Months", "price": 75,  "days": 90},
            "6m":  {"label": "6 Months", "price": 150, "days": 180},
            "12m": {"label": "1 Year",   "price": 300, "days": 365},
        },
    },
    "all_bots": {
        "name": "👑 All Bots Premium (Combo)",
        "username": "@CinephilesRobot",
        "usernames": ["@CinephilesRobot", "@Mawamoviesbot", "@ML_FILES_ROBOT", "@Mlfiletolinkbot", "@ML_File2Link_Bot"],
        "description": (
            "<b>👑 ALL BOTS PREMIUM — ULTIMATE COMBO PLAN</b>\n\n"
            "<b>🌟 GET ACCESS TO EVERY SINGLE BOT IN ONE PLAN!</b>\n\n"
            "<b>✅ INCLUDES ALL OF THESE:</b>\n"
            "<blockquote><b>🎬 Cinephiles + Mawa Movies Bot\n"
            "🎞️ ML_Files 3.0 (DVD + HD)\n"
            "🔗 File to Link Bot\n"
            "🔗 File 2 Link Bot 2.0</b></blockquote>\n\n"
            "<blockquote><b>💎 BEST VALUE — SAVE MORE WITH LONGER PLANS!\n"
            "💎 ONE PAYMENT — ALL ACCESS</b></blockquote>\n\n"
            "<b>👇 SELECT YOUR PREMIUM PLAN BELOW:</b>"
        ),
        "plans": {
            "1m":  {"label": "1 Month",  "price": 80,   "days": 30},
            "2m":  {"label": "2 Months", "price": 160,  "days": 60},
            "3m":  {"label": "3 Months", "price": 320,  "days": 90},
            "6m":  {"label": "6 Months", "price": 640,  "days": 180},
            "12m": {"label": "1 Year",   "price": 1280, "days": 365},
        },
    },
}


def bot_usernames(bot) -> list:
    """All bot usernames a plan covers (combo = every bot in it)."""
    names = (bot or {}).get("usernames") or []
    if not names and (bot or {}).get("username"):
        names = [bot["username"]]
    return list(names)


def bot_username_text(bot) -> str:
    """'@A' for single plans, '@A + @B' for combo plans."""
    return " + ".join(bot_usernames(bot))


def bot_label(bot) -> str:
    """'Bot' for single plans, 'Bots' for combo plans."""
    return "Bots" if len(bot_usernames(bot)) > 1 else "Bot"
