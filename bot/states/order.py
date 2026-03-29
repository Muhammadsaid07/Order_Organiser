from aiogram.fsm.state import State, StatesGroup

class OrderStates(StatesGroup):
    waiting_for_main_choice = State()
    
    # Flow 1: Uxod Nabor
    waiting_for_age = State()
    waiting_for_skin_type = State()
    waiting_for_skin_problem = State()
    waiting_for_current_products = State()
    waiting_for_nabor_content = State()
    waiting_for_shipping_date = State()
    waiting_for_shipping_type = State()
    
    # Flow 2: Zakaz Tayyor
    waiting_for_order_type = State()
    waiting_for_list = State()
    
    # Flow 3: Boshqa savol
    waiting_for_question = State()
    
    # Conversation
    waiting_for_user_reply = State()
    
    # Common User Info
    waiting_for_name = State()
    waiting_for_location = State()
    waiting_for_phone = State()
    
    waiting_for_confirmation = State()

class AdminStates(StatesGroup):
    waiting_for_price = State()
    waiting_for_reply = State()
    waiting_for_broadcast = State()
