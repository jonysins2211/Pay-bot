"""
MongoDB Database Layer for ML Payment Bot
Collections:
  - active_subs   : { _id: user_id, subs: [ {bot_key, plan_key, expiry, expiry_raw} ] }
  - user_history  : { _id: user_id, history: [ {bot_name, plan, amount, date, status} ] }
  - pending_pays  : { _id: pid, user_id, username, first_name, bot_key, plan_key, amount, ts, chat_id }
  - banned_users  : { _id: user_id, reason: str, banned_at: str, banned_by: int }
  - promo_codes   : { _id: CODE, type: "percent"|"flat", value: int, max_uses: int|None, uses: int, created_at: str, created_by: int }
"""

import logging
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from info import MONGO_URL, PROMO_ENABLED

logger = logging.getLogger(__name__)

# ── Connect ───────────────────────────────────────────────────
_client = AsyncIOMotorClient(MONGO_URL)
_db     = _client["PaymentBot"]

subs_col    = _db["active_subs"]
history_col = _db["user_history"]
pending_col = _db["pending_pays"]
banned_col  = _db["banned_users"]
promo_col   = _db["promo_codes"]
settings_col = _db["settings"]

logger.info("✅ MongoDB connected")


# ══════════════════════════════════════════════════════════════
#  PENDING PAYMENTS
# ══════════════════════════════════════════════════════════════

async def add_pending(pid: str, data: dict):
    await pending_col.update_one(
        {"_id": pid},
        {"$set": data},
        upsert=True
    )

async def get_pending(pid: str) -> dict | None:
    doc = await pending_col.find_one({"_id": pid})
    if doc:
        doc.pop("_id", None)
    return doc

async def del_pending(pid: str):
    await pending_col.delete_one({"_id": pid})

async def get_all_pending() -> dict:
    result = {}
    async for doc in pending_col.find():
        pid = doc.pop("_id")
        result[pid] = doc
    return result


# ══════════════════════════════════════════════════════════════
#  ACTIVE SUBSCRIPTIONS
# ══════════════════════════════════════════════════════════════

async def get_subs(user_id: int) -> list:
    doc = await subs_col.find_one({"_id": user_id})
    return doc.get("subs", []) if doc else []

async def set_subs(user_id: int, subs: list):
    await subs_col.update_one(
        {"_id": user_id},
        {"$set": {"subs": subs}},
        upsert=True
    )

async def add_sub(user_id: int, sub: dict):
    subs = await get_subs(user_id)
    subs.append(sub)
    await set_subs(user_id, subs)

async def get_all_subs() -> dict:
    result = {}
    async for doc in subs_col.find():
        uid = doc.pop("_id")
        result[uid] = doc.get("subs", [])
    return result


# ══════════════════════════════════════════════════════════════
#  USER HISTORY
# ══════════════════════════════════════════════════════════════

async def get_history(user_id: int) -> list:
    doc = await history_col.find_one({"_id": user_id})
    return doc.get("history", []) if doc else []

async def get_all_history() -> dict:
    result = {}
    async for doc in history_col.find():
        uid = doc.pop("_id")
        result[uid] = doc.get("history", [])
    return result

async def add_history(user_id: int, tx: dict):
    await history_col.update_one(
        {"_id": user_id},
        {"$push": {"history": tx}},
        upsert=True
    )


# ══════════════════════════════════════════════════════════════
#  PROMO CODES
# ══════════════════════════════════════════════════════════════

async def add_promo(code: str, data: dict):
    await promo_col.update_one(
        {"_id": code},
        {"$set": data},
        upsert=True
    )

async def get_promo(code: str) -> dict | None:
    doc = await promo_col.find_one({"_id": code})
    if doc:
        doc.pop("_id", None)
    return doc

async def del_promo(code: str):
    await promo_col.delete_one({"_id": code})

async def get_all_promos() -> dict:
    result = {}
    async for doc in promo_col.find():
        code = doc.pop("_id")
        result[code] = doc
    return result

async def use_promo(code: str) -> bool:
    """Atomically consume one use of a promo code.

    Returns True only if the code exists and has a use left (unlimited
    when max_uses is None). The check and the increment happen in one
    update, so two users racing for the last use cannot both get it.
    """
    result = await promo_col.update_one(
        {"_id": code, "$or": [
            {"max_uses": None},
            {"$expr": {"$lt": ["$uses", "$max_uses"]}},
        ]},
        {"$inc": {"uses": 1}},
    )
    return result.modified_count == 1


# ══════════════════════════════════════════════════════════════
#  BANNED USERS
# ══════════════════════════════════════════════════════════════

async def ban_user(user_id: int, reason: str, banned_by: int):
    await banned_col.update_one(
        {"_id": user_id},
        {"$set": {
            "reason": reason,
            "banned_by": banned_by,
            "banned_at": datetime.now().isoformat(),
        }},
        upsert=True
    )

async def unban_user(user_id: int):
    await banned_col.delete_one({"_id": user_id})

async def get_ban(user_id: int) -> dict | None:
    doc = await banned_col.find_one({"_id": user_id})
    if doc:
        doc.pop("_id", None)
    return doc

async def get_all_bans() -> dict:
    result = {}
    async for doc in banned_col.find():
        uid = doc.pop("_id")
        result[uid] = doc
    return result


# ══════════════════════════════════════════════════════════════
#  SETTINGS (runtime toggles, e.g. promo on/off)
# ══════════════════════════════════════════════════════════════

# In-memory cache so sync keyboard builders can hide/show the promo
# button immediately. Starts from the PROMO_ENABLED config default;
# the DB value (set via /promo on|off) overrides it once read/set.
_promo_enabled_cache = PROMO_ENABLED


def promo_enabled_cached() -> bool:
    return _promo_enabled_cache


async def is_promo_enabled() -> bool:
    """Current promo on/off state: DB value, else config default."""
    global _promo_enabled_cache
    try:
        doc = await settings_col.find_one({"_id": "promo_enabled"})
    except Exception as e:
        logger.warning(f"Promo setting read: {e}")
        return _promo_enabled_cache
    if doc is not None:
        _promo_enabled_cache = bool(doc.get("value", PROMO_ENABLED))
    return _promo_enabled_cache


async def set_promo_enabled(enabled: bool) -> bool:
    """Save promo on/off to DB and update cache (no restart needed)."""
    global _promo_enabled_cache
    await settings_col.update_one(
        {"_id": "promo_enabled"},
        {"$set": {"value": bool(enabled)}},
        upsert=True,
    )
    _promo_enabled_cache = bool(enabled)
    return _promo_enabled_cache
