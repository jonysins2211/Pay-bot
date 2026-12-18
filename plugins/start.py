import logging
from pyrogram import Client, filters
from pyrogram.types import Message

from info import BANNER_IMAGE, BOTS
from keyboards import main_menu_kb, home_kb, plan_kb
from utils import user_state, clear_user_pending, reply_if_banned, esc

logger = logging.getLogger(__name__)

# Deep link: t.me/<bot>?start=premium_ml_files opens only the ML Files
# premium page (its description + plans) instead of the all-bots menu.
# The plan buttons are the existing plan_kb("ml_files") ones, so tapping
# a plan goes through the unchanged plan:ml_files:<plan> payment flow.
ML_FILES_START_PARAM = "premium_ml_files"
ML_FILES_BOT_KEY = "ml_files"


def _start_param(message: Message) -> str:
    """The single /start argument, or "" when there is none / more than one."""
    command = getattr(message, "command", None)
    if command:
        args = list(command[1:])
    else:
        parts = (getattr(message, "text", "") or "").split()
        args = parts[1:] if parts else []
    return args[0] if len(args) == 1 else ""


@Client.on_message(filters.command("start") & filters.private)
async def start_cmd(client: Client, message: Message):
    if await reply_if_banned(message):
        return

    user = message.from_user
    await clear_user_pending(user.id, client)
    user_state.pop(user.id, None)

    # /start premium_ml_files: only ML Files premium details/plans.
    # Normal /start and any unknown/other parameter fall through to the
    # unchanged all-bots welcome below.
    if _start_param(message) == ML_FILES_START_PARAM:
        bot = BOTS.get(ML_FILES_BOT_KEY)
        if bot:
            user_state[user.id] = {"bot_key": ML_FILES_BOT_KEY}
            if BANNER_IMAGE:
                await message.reply_photo(
                    photo=BANNER_IMAGE,
                    caption=bot["description"],
                    reply_markup=plan_kb(ML_FILES_BOT_KEY),
                )
            else:
                await message.reply_text(
                    bot["description"],
                    reply_markup=plan_kb(ML_FILES_BOT_KEY),
                )
            return

    welcome = (
        f"<b>👋 Hello {esc(user.first_name)}!</b>\n\n"
        f"<b>🚀 Welcome to ML Payment Bot!</b>\n"
        f"<b>💳 Fast • Secure • Reliable Payments</b>\n\n"
        f"<b>✨ What you can do:</b>\n"
        f"<blockquote><b>• Access Premium Bots\n"
        f"• Premium Files to Link bots\n"
        f"• Get Combo Deals\n"
        f"• Instant Support</b></blockquote>\n\n"
        f"<b>👇 Use the buttons below to continue</b>"
    )

    if BANNER_IMAGE:
        await message.reply_photo(
            photo=BANNER_IMAGE,
            caption=welcome,
            reply_markup=main_menu_kb()
        )
    else:
        await message.reply_text(welcome, reply_markup=main_menu_kb())


@Client.on_message(filters.command("cancel") & filters.private)
async def cancel_cmd(client: Client, message: Message):
    if await reply_if_banned(message):
        return

    user  = message.from_user
    await clear_user_pending(user.id, client)
    user_state.pop(user.id, None)
    await message.reply_text(
        "<b>❌ Process cancelled.</b>\n"
        "<b>Use /start to begin again.</b>",
        reply_markup=home_kb(),
    )
