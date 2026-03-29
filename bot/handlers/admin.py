from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from bot.config import ADMIN_ID
from bot.database import db
from bot.translations import TRANSLATIONS
from bot.states.order import AdminStates
from bot.keyboards.inline import get_db_clear_kb, get_user_reply_kb

router = Router()

@router.message(F.from_user.id == ADMIN_ID, Command("clear_db"))
async def cmd_clear_db(message: Message):
    await message.answer(
        TRANSLATIONS['uz']['clear_db_confirm'],
        reply_markup=get_db_clear_kb(),
        parse_mode="Markdown"
    )

@router.callback_query(F.from_user.id == ADMIN_ID, F.data == "admin_clear_db_confirm")
async def process_clear_db_confirm(callback: CallbackQuery):
    db.clear_all_data()
    await callback.message.edit_text(TRANSLATIONS['uz']['db_cleared'])
    await callback.answer()

@router.callback_query(F.from_user.id == ADMIN_ID, F.data == "admin_clear_db_cancel")
async def process_clear_db_cancel(callback: CallbackQuery):
    await callback.message.delete()
    await callback.answer()

@router.message(F.from_user.id == ADMIN_ID, Command("broadcast"))
async def cmd_broadcast(message: Message, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast)
    await message.answer(TRANSLATIONS['uz']['admin_broadcast_prompt'])

@router.message(F.from_user.id == ADMIN_ID, AdminStates.waiting_for_broadcast)
async def process_broadcast(message: Message, state: FSMContext, bot: Bot):
    broadcast_text = message.text
    users = db.get_all_users()
    
    await message.answer(TRANSLATIONS['uz']['broadcast_started'])
    
    count = 0
    for user_id in users:
        try:
            # Don't send to admin themselves if they are in the users table
            if user_id == ADMIN_ID:
                continue
                
            await bot.send_message(
                user_id, 
                TRANSLATIONS['uz']['broadcast_msg_prefix'] + broadcast_text,
                reply_markup=get_user_reply_kb(),
                parse_mode="Markdown"
            )
            count += 1
        except Exception as e:
            print(f"Failed to send broadcast to {user_id}: {e}")
            
    await message.answer(TRANSLATIONS['uz']['broadcast_finished'].format(count=count))
    await state.clear()

# Filter for admin only
@router.callback_query(F.from_user.id == ADMIN_ID, F.data.startswith("admin_"))
async def process_admin_action(callback: CallbackQuery, state: FSMContext, bot: Bot):
    action_parts = callback.data.split("_")
    # admin_set_price_123 -> ["admin", "set", "price", "123"]
    # admin_confirm_123 -> ["admin", "confirm", "123"]
    # admin_reply_user_123 -> ["admin", "reply", "user", "123"]
    
    if "set_price" in callback.data:
        order_id = int(action_parts[-1])
        await state.update_data(admin_order_id=order_id)
        await state.set_state(AdminStates.waiting_for_price)
        await callback.message.answer(TRANSLATIONS['uz']['admin_set_price_prompt'].format(order_id=order_id))
        await callback.answer()
        return
    
    if "reply" in callback.data:
        # Capture the text of the message the admin is replying to
        original_text = callback.message.text or callback.message.caption or "..."
        # Clean up the original text (remove buttons part if it's there)
        original_text = original_text.split("\n\n💰 Narxni belgilash")[0].split("\n\n💬 Javob berish")[0]

        if "user" in callback.data:
            user_id = int(action_parts[-1])
        else:
            order_id = int(action_parts[-1])
            order = db.get_order(order_id)
            if not order:
                await callback.answer("Order not found")
                return
            user_id = order['user_id']
            
        await state.update_data(admin_reply_user_id=user_id, admin_original_message=original_text)
        await state.set_state(AdminStates.waiting_for_reply)
        await callback.message.answer(TRANSLATIONS['uz']['admin_reply_prompt'].format(user_id=user_id))
        await callback.answer()
        return

    if "reject" in callback.data:
        order_id = int(action_parts[-1])
        db.update_status(order_id, "REJECTED")
        order = db.get_order(order_id)
        user_id = order['user_id']
        
        await bot.send_message(
            user_id, 
            TRANSLATIONS['uz']['order_rejected_user'].format(order_id=order_id),
            reply_markup=get_user_reply_kb()
        )
        await callback.message.edit_text(callback.message.text + f"\n\n❌ {TRANSLATIONS['uz']['order_rejected_success']}", parse_mode="Markdown")
        await callback.answer(TRANSLATIONS['uz']['order_rejected_success'])
        return

    # Handle Confirm and Deliver
    action = action_parts[1]
    order_id = int(action_parts[2])
    
    order = db.get_order(order_id)
    if not order:
        await callback.answer(TRANSLATIONS['uz']['order_not_found'])
        return

    user_id = order['user_id']
    
    if action == "confirm":
        db.update_status(order_id, "CONFIRMED")
        new_status_text = TRANSLATIONS['uz']['admin_confirmed_status']
        user_notification = TRANSLATIONS['uz']['order_confirmed_user'].format(order_id=order_id)
    elif action == "deliver":
        db.update_status(order_id, "DELIVERED")
        new_status_text = TRANSLATIONS['uz']['admin_delivered_status']
        user_notification = TRANSLATIONS['uz']['order_delivered_user'].format(order_id=order_id)
    else:
        return

    # Update admin message
    await callback.message.edit_text(callback.message.text + f"\n\n{new_status_text}", parse_mode="Markdown")
    await callback.answer(new_status_text)

    # Notify User
    try:
        await bot.send_message(
            user_id, 
            user_notification, 
            reply_markup=get_user_reply_kb(),
            parse_mode="Markdown"
        )
    except Exception as e:
        print(f"Error notifying user {user_id}: {e}")

@router.message(F.from_user.id == ADMIN_ID, AdminStates.waiting_for_price)
async def admin_process_price(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    order_id = data['admin_order_id']
    price = message.text
    
    db.set_final_price(order_id, price)
    order = db.get_order(order_id)
    
    user_id = order['user_id']
    
    invoice = TRANSLATIONS['uz']['invoice_msg'].format(
        order_id=order_id,
        price=price
    )
    
    try:
        await bot.send_message(
            user_id, 
            invoice, 
            reply_markup=get_user_reply_kb(),
            parse_mode="Markdown"
        )
        await message.answer(TRANSLATIONS['uz']['price_set_success'])
    except Exception as e:
        await message.answer(f"Error sending invoice: {e}")
        
    await state.clear()

@router.message(F.from_user.id == ADMIN_ID, AdminStates.waiting_for_reply)
async def admin_process_reply(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    user_id = data['admin_reply_user_id']
    original_message = data.get('admin_original_message', '...')
    
    reply_msg = TRANSLATIONS['uz']['reply_from_admin'].format(
        original_message=original_message,
        message=message.text
    )
    
    try:
        await bot.send_message(
            user_id, 
            reply_msg, 
            reply_markup=get_user_reply_kb(),
            parse_mode="Markdown"
        )
        await message.answer(TRANSLATIONS['uz']['reply_sent_success'])
    except Exception as e:
        await message.answer(f"Error sending reply: {e}")
        
    await state.clear()
