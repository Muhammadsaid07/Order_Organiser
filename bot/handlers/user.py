from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from bot.keyboards.inline import (
    get_main_menu, 
    get_confirmation_kb, 
    get_admin_order_kb,
    get_shipping_type_kb,
    get_order_type_kb,
    get_user_reply_kb,
    get_admin_reply_only_kb
)
from bot.states.order import OrderStates
from bot.config import ADMIN_ID
from bot.database import db
from bot.translations import TRANSLATIONS

router = Router()

# --- Conversation ---

@router.callback_query(F.data == "user_reply")
async def user_reply_start(callback: CallbackQuery, state: FSMContext):
    # Capture the text of the message the user is replying to
    original_text = callback.message.text or callback.message.caption or "..."
    # Clean up the original text (remove "💬 Javob berish" part if it's there)
    original_text = original_text.split("\n\n💬 Javob berish")[0]
    
    await state.update_data(original_message=original_text)
    await state.set_state(OrderStates.waiting_for_user_reply)
    await callback.message.answer(TRANSLATIONS['uz']['user_reply_prompt'])
    await callback.answer()

@router.message(OrderStates.waiting_for_user_reply)
async def process_user_reply(message: Message, state: FSMContext):
    user_id = message.from_user.id
    reply_text = message.text
    data = await state.get_data()
    original_message = data.get('original_message', '...')
    
    # Fetch user info for admin
    user_info = db.get_user_info(user_id)
    
    # Check if this is a reply to a broadcast
    is_broadcast = TRANSLATIONS['uz']['broadcast_msg_prefix'].strip() in original_message
    
    template = 'reply_from_user_broadcast' if is_broadcast else 'reply_from_user'
    
    admin_msg = TRANSLATIONS['uz'][template].format(
        user_id=user_id,
        name=user_info['name'],
        phone=user_info['phone'],
        location=user_info['location'],
        original_message=original_message,
        message=reply_text
    )
    
    try:
        await message.bot.send_message(
            ADMIN_ID,
            admin_msg,
            reply_markup=get_admin_reply_only_kb(user_id),
            parse_mode="Markdown"
        )
        await message.answer(TRANSLATIONS['uz']['reply_sent_to_admin_success'])
    except Exception as e:
        print(f"Failed to notify admin: {e}")
        
    await state.clear()

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    is_admin = user_id == ADMIN_ID
    
    # Register user in database
    db.set_user_lang(user_id, 'uz')
    
    if is_admin:
        await message.answer(
            TRANSLATIONS['uz']['admin_welcome'],
            reply_markup=get_main_menu(is_admin=True),
            parse_mode="Markdown"
        )
    else:
        await message.answer(
            TRANSLATIONS['uz']['welcome'],
            reply_markup=get_main_menu()
        )

@router.message(Command("cancel"))
@router.callback_query(F.data == "cancel_order")
async def cmd_cancel(event: Message | CallbackQuery, state: FSMContext):
    await state.clear()
    user_id = event.from_user.id
    text = TRANSLATIONS['uz']['order_cancelled']
    is_admin = user_id == ADMIN_ID
    if isinstance(event, Message):
        await event.answer(text, reply_markup=get_main_menu(is_admin=is_admin))
    else:
        await event.message.edit_text(text, reply_markup=get_main_menu(is_admin=is_admin))

# --- Flow Selection ---

@router.callback_query(F.data == "flow_uxod")
async def flow_uxod(callback: CallbackQuery, state: FSMContext):
    await state.update_data(order_type="uxod_nabor")
    await state.set_state(OrderStates.waiting_for_age)
    await callback.message.edit_text(TRANSLATIONS['uz']['age_prompt'])

@router.callback_query(F.data == "flow_zakaz")
async def flow_zakaz(callback: CallbackQuery, state: FSMContext):
    await state.update_data(order_type="zakaz_tayyor")
    await state.set_state(OrderStates.waiting_for_order_type)
    await callback.message.edit_text(TRANSLATIONS['uz']['order_type_prompt'], reply_markup=get_order_type_kb())

@router.callback_query(F.data == "flow_savol")
async def flow_savol(callback: CallbackQuery, state: FSMContext):
    await state.update_data(order_type="boshqa_savol")
    await state.set_state(OrderStates.waiting_for_question)
    await callback.message.edit_text(TRANSLATIONS['uz']['question_prompt'])

# --- Flow 1: Uxod Nabor Steps ---

@router.message(OrderStates.waiting_for_age)
async def process_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    await state.set_state(OrderStates.waiting_for_skin_type)
    await message.answer(TRANSLATIONS['uz']['skin_type_prompt'])

@router.message(OrderStates.waiting_for_skin_type)
async def process_skin_type(message: Message, state: FSMContext):
    await state.update_data(skin_type=message.text)
    await state.set_state(OrderStates.waiting_for_skin_problem)
    await message.answer(TRANSLATIONS['uz']['skin_problem_prompt'])

@router.message(OrderStates.waiting_for_skin_problem)
async def process_skin_problem(message: Message, state: FSMContext):
    await state.update_data(skin_problem=message.text)
    await state.set_state(OrderStates.waiting_for_current_products)
    await message.answer(TRANSLATIONS['uz']['current_products_prompt'])

@router.message(OrderStates.waiting_for_current_products)
async def process_current_products(message: Message, state: FSMContext):
    await state.update_data(current_products=message.text)
    await state.set_state(OrderStates.waiting_for_nabor_content)
    await message.answer(TRANSLATIONS['uz']['nabor_content_prompt'])

@router.message(OrderStates.waiting_for_nabor_content)
async def process_nabor_content(message: Message, state: FSMContext):
    await state.update_data(nabor_content=message.text)
    await state.set_state(OrderStates.waiting_for_shipping_date)
    await message.answer(TRANSLATIONS['uz']['shipping_date_prompt'])

@router.message(OrderStates.waiting_for_shipping_date)
async def process_shipping_date(message: Message, state: FSMContext):
    await state.update_data(shipping_date=message.text)
    await state.set_state(OrderStates.waiting_for_shipping_type)
    await message.answer(TRANSLATIONS['uz']['shipping_type_prompt'], reply_markup=get_shipping_type_kb())

@router.callback_query(OrderStates.waiting_for_shipping_type, F.data.startswith("ship_"))
async def process_shipping_type(callback: CallbackQuery, state: FSMContext):
    ship_type = "EMU" if callback.data == "ship_emu" else "BTS"
    await state.update_data(shipping_type=ship_type)
    await state.set_state(OrderStates.waiting_for_name)
    await callback.message.edit_text(TRANSLATIONS['uz']['name_prompt'])

# --- Flow 2: Zakaz Tayyor Steps ---

@router.callback_query(OrderStates.waiting_for_order_type, F.data.startswith("type_"))
async def process_order_type(callback: CallbackQuery, state: FSMContext):
    order_type_val = "Optom" if callback.data == "type_optom" else "Donali"
    await state.update_data(order_type_detail=order_type_val)
    await state.set_state(OrderStates.waiting_for_list)
    await callback.message.edit_text(TRANSLATIONS['uz']['list_prompt'])

@router.message(OrderStates.waiting_for_list)
async def process_list(message: Message, state: FSMContext):
    await state.update_data(product_list=message.text)
    await state.set_state(OrderStates.waiting_for_name)
    await message.answer(TRANSLATIONS['uz']['name_prompt'])

# --- Flow 3: Boshqa Savol Steps ---

@router.message(OrderStates.waiting_for_question)
async def process_question(message: Message, state: FSMContext):
    await state.update_data(question=message.text)
    # For question, we still might want name/phone to contact back
    await state.set_state(OrderStates.waiting_for_name)
    await message.answer(TRANSLATIONS['uz']['name_prompt'])

# --- Common User Info Steps ---

@router.message(OrderStates.waiting_for_name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(OrderStates.waiting_for_location)
    await message.answer(TRANSLATIONS['uz']['location_prompt'])

@router.message(OrderStates.waiting_for_location)
async def process_location(message: Message, state: FSMContext):
    await state.update_data(location=message.text)
    await state.set_state(OrderStates.waiting_for_phone)
    await message.answer(TRANSLATIONS['uz']['phone_prompt'])

@router.message(OrderStates.waiting_for_phone)
async def process_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    
    data = await state.get_data()
    order_type = data['order_type']
    
    details = ""
    if order_type == "uxod_nabor":
        details = (
            f"🔢 **Yosh:** {data['age']}\n"
            f"🧴 **Yuz turi:** {data['skin_type']}\n"
            f"⚠️ **Muammo:** {data['skin_problem']}\n"
            f"🧼 **Ishlatayotgan mahsulotlar:** {data['current_products']}\n"
            f"🎁 **Nabor tarkibi:** {data['nabor_content']}\n"
            f"📅 **Pochta vaqti:** {data['shipping_date']}\n"
            f"🚚 **Pochta turi:** {data['shipping_type']}"
        )
    elif order_type == "zakaz_tayyor":
        details = (
            f"🛍 **Turi:** {data['order_type_detail']}\n"
            f"📝 **Ro'yxat:** {data['product_list']}"
        )
    elif order_type == "boshqa_savol":
        details = f"💬 **Savol:** {data['question']}"

    summary = (
        f"{TRANSLATIONS['uz']['order_summary_title']}\n\n"
        f"{details}\n\n"
        f"👤 **Ism:** {data['name']}\n"
        f"📍 **Manzil:** {data['location']}\n"
        f"📞 **Tel:** {data['phone']}\n\n"
        f"{TRANSLATIONS['uz']['is_correct']}"
    )
    
    await state.update_data(details_formatted=details)
    await state.set_state(OrderStates.waiting_for_confirmation)
    await message.answer(summary, reply_markup=get_confirmation_kb(), parse_mode="Markdown")

@router.callback_query(OrderStates.waiting_for_confirmation, F.data == "confirm_order")
async def confirm_order(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    
    # Save to database
    order_id = db.add_order(
        user_id=callback.from_user.id,
        order_type=data['order_type'],
        details=data['details_formatted'],
        name=data['name'],
        phone=data['phone'],
        location=data['location']
    )
    
    # Update user info in users table for future replies
    db.update_user_info(
        user_id=callback.from_user.id,
        name=data['name'],
        phone=data['phone'],
        location=data['location']
    )
    
    await callback.message.edit_text(
        TRANSLATIONS['uz']['order_sent'],
        reply_markup=get_user_reply_kb()
    )
    
    # Notify Admin
    admin_msg = TRANSLATIONS['uz']['admin_new_request'].format(
        order_id=order_id,
        name=data['name'],
        phone=data['phone'],
        location=data['location'],
        details=data['details_formatted']
    )
    
    try:
        await callback.bot.send_message(
            ADMIN_ID, 
            admin_msg, 
            reply_markup=get_admin_order_kb(order_id),
            parse_mode="Markdown"
        )
    except Exception as e:
        print(f"Failed to notify admin: {e}")

    await state.clear()
    await callback.answer()
