from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.translations import TRANSLATIONS

def get_main_menu(is_admin=False):
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_uxod_nabor'], callback_data="flow_uxod"))
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_zakaz_tayyor'], callback_data="flow_zakaz"))
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_boshqa_savol'], callback_data="flow_savol"))
    return builder.as_markup()

def get_shipping_type_kb():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_emu'], callback_data="ship_emu"),
        InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_bts'], callback_data="ship_bts")
    )
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['cancel_order_btn'], callback_data="cancel_order"))
    return builder.as_markup()

def get_order_type_kb():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_optom'], callback_data="type_optom"),
        InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_donali'], callback_data="type_donali")
    )
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['cancel_order_btn'], callback_data="cancel_order"))
    return builder.as_markup()

def get_confirmation_kb():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['confirm_order_btn'], callback_data="confirm_order"),
        InlineKeyboardButton(text=TRANSLATIONS['uz']['cancel_order_btn'], callback_data="cancel_order")
    )
    return builder.as_markup()

def get_admin_order_kb(order_id: int):
    builder = InlineKeyboardBuilder()
    
    # Row 1: Set Price and Reply
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['admin_set_price_btn'], callback_data=f"admin_set_price_{order_id}"),
        InlineKeyboardButton(text=TRANSLATIONS['uz']['admin_reply_btn'], callback_data=f"admin_reply_{order_id}")
    )
    
    # Row 2: Reject
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['admin_reject_btn'], callback_data=f"admin_reject_{order_id}")
    )
    
    # Row 3: Confirm and Deliver
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['confirm_order_btn'], callback_data=f"admin_confirm_{order_id}"),
        InlineKeyboardButton(text=TRANSLATIONS['uz']['delivered_btn'], callback_data=f"admin_deliver_{order_id}")
    )
    
    return builder.as_markup()

def get_user_reply_kb():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['user_reply_btn'], callback_data="user_reply"))
    return builder.as_markup()

def get_admin_reply_only_kb(user_id: int):
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=TRANSLATIONS['uz']['admin_reply_btn'], callback_data=f"admin_reply_user_{user_id}"))
    return builder.as_markup()

def get_db_clear_kb():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_clear_yes'], callback_data="admin_clear_db_confirm"),
        InlineKeyboardButton(text=TRANSLATIONS['uz']['btn_clear_no'], callback_data="admin_clear_db_cancel")
    )
    return builder.as_markup()
