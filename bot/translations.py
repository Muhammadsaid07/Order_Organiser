
TRANSLATIONS = {
    'uz': {
        'welcome': "Assalomu alaykum! Men Yuin_korean_cosmetics kanali adminining yordamchisiman. Sizga qanday yordam bera olaman?",
        'admin_welcome': "👨‍💼 **Assalomu alaykum, Admin!**\n\nYangi buyurtmalar shu yerda qabul qilinadi.",
        
        # Main Menu Buttons
        'btn_uxod_nabor': "🧴 Uxod nabor yig'ib bering",
        'btn_zakaz_tayyor': "📦 Zakazim tayyor yig'ib bering",
        'btn_boshqa_savol': "💬 Boshqa savolim bor",
        
        # Common
        'cancel_order_btn': "❌ Bekor qilish",
        'confirm_order_btn': "✅ Tasdiqlash",
        'delivered_btn': "🚚 Yetkazib berildi",
        'order_sent': "✅ Ma'lumotlaringiz yuborildi! Admin tez orada siz bilan bog'lanadi.",
        'order_cancelled': "❌ Bekor qilindi. Istalgan vaqtda qaytadan boshlashingiz mumkin.",
        'order_not_found': "❌ Buyurtma topilmadi!",
        'order_summary_title': "📝 **Ma'lumotlar tafsilotlari**",
        'is_correct': "Ma'lumotlar to'g'rimi?",
        
        # Flow 1: Uxod Nabor
        'age_prompt': "🔢 Yoshingizni kiriting:",
        'skin_type_prompt': "🧴 Yuzingiz turi qanaqa? (Masalan: quruq, yog'li, aralash)",
        'skin_problem_prompt': "⚠️ Yuzingizda qanday muammolar bor? (Masalan: husnbuzar, dog'lar, ajinlar)",
        'current_products_prompt': "🧼 Hozirda qanday mahsulotlarni ishlatyapsiz?",
        'nabor_content_prompt': "🎁 Naborda nimalar bo'lishini xohlaysiz? (Masalan: penka, tonik, krem)",
        'shipping_date_prompt': "📅 Pochta qachon qilinsin?",
        'shipping_type_prompt': "🚚 Pochta turini tanlang:",
        'btn_emu': "EMU",
        'btn_bts': "BTS",
        
        # Flow 2: Zakaz Tayyor
        'order_type_prompt': "🛍 Buyurtma turini tanlang:",
        'btn_optom': "Optom",
        'btn_donali': "Donali",
        'list_prompt': "📝 Buyurtma qilmoqchi bo'lgan mahsulotlar ro'yxatini yozing:",
        
        # Flow 3: Boshqa savol
        'question_prompt': "💬 Savolingizni yozing:",
        
        # User Info
        'name_prompt': "👤 Ismingizni kiriting:",
        'location_prompt': "📍 Manzilingizni to'liq yozing:",
        'phone_prompt': "📞 Telefon raqamingizni kiriting:",
        
        # Admin
        'admin_new_request': "🆕 **Yangi murojaat #{order_id}**\n\n👤 **Mijoz:** {name}\n📞 **Telefon:** {phone}\n📍 **Manzil:** {location}\n\n{details}",
        'admin_set_price_btn': "💰 Narxni belgilash",
        'admin_reply_btn': "💬 Javob berish",
        'admin_reject_btn': "❌ Rad etish",
        'admin_set_price_prompt': "💰 Buyurtma #{order_id} uchun narxni kiriting:",
        'admin_reply_prompt': "💬 Mijozga (ID: {user_id}) javobingizni yozing:",
        'price_set_success': "✅ Narx mijozga yuborildi.",
        'reply_sent_success': "✅ Javobingiz mijozga yuborildi.",
        'reply_sent_to_admin_success': "✅ Javobingiz adminga yuborildi.",
        'order_rejected_success': "❌ Murojaat rad etildi.",
        'invoice_msg': "🧾 **Buyurtma #{order_id} uchun hisob-faktura**\n\n💰 **Umumiy narx:** {price}\n\nTo'lovni amalga oshirish uchun admin bilan bog'laning.",
        'reply_from_admin': "💬 **Admindan javob:**\n\n> {original_message}\n\n**Javob:** {message}",
        'reply_from_user': "💬 **Mijozdan javob (ID: {user_id}):**\n\n> {original_message}\n\n**Javob:** {message}",
        'reply_from_user_broadcast': "📢 **Mijozdan xabarga javob (ID: {user_id}):**\n\n> {original_message}\n\n**Javob:** {message}",
        'user_reply_prompt': "💬 Admin uchun javobingizni yozing:",
        'user_reply_btn': "💬 Javob berish",
        'order_rejected_user': "❌ Kechirasiz, sizning #{order_id} raqamli murojaatingiz rad etildi.",
        'order_confirmed_user': "✅ Sizning #{order_id} raqamli buyurtmangiz tasdiqlandi!",
        'order_delivered_user': "🚚 Sizning #{order_id} raqamli buyurtmangiz yetkazib berildi!",
        'admin_confirmed_status': "Holati: ✅ TASDIQLANDI",
        'admin_delivered_status': "Holati: 🚚 YETKAZIB BERILDI",
        
        # Debug
        'debug_is_admin': "✅ Siz adminsiz.",
        'debug_not_admin': "❌ Siz admin emassiz. (Admin ID: `{admin_id}`)",
        'debug_title': "🔍 **Debug ma'lumotlari**\n\nSizning ID: `{user_id}`\nSozlangan Admin ID: `{admin_id}`\nHolat: {status}",
        
        # Errors
        'invalid_input': "Iltimos, ma'lumotni to'g'ri kiriting.",
        
        # Database Clear
        'clear_db_confirm': "⚠️ **DIQQAT!** Haqiqatan ham barcha ma'lumotlarni (buyurtmalar va foydalanuvchilar) o'chirib tashlamoqchimisiz? Bu amalni ortga qaytarib bo'lmaydi.",
        'db_cleared': "✅ Barcha ma'lumotlar muvaffaqiyatli o'chirildi.",
        'btn_clear_yes': "🗑 Ha, hamma narsani o'chirish",
        'btn_clear_no': "❌ Bekor qilish",
        
        # Broadcast
        'admin_broadcast_prompt': "📢 Hamma foydalanuvchilarga yubormoqchi bo'lgan xabaringizni yozing:",
        'broadcast_msg_prefix': "📢 **ADMIN XABARI:**\n\n",
        'broadcast_started': "⏳ Xabar yuborish boshlandi...",
        'broadcast_finished': "✅ Xabar {count} ta foydalanuvchiga yuborildi.",
    }
}
