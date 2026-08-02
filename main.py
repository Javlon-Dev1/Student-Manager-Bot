from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, Filters, MessageHandler, CommandHandler, ConversationHandler

from bot import set_bot

import os
from dotenv import load_dotenv

import db

load_dotenv()

TOKEN = os.getenv('TOKEN')

(
    NAME,
    PHONE,
    AGE,
    COURSE,
    MAIN_MENU,
    EDIT_DATA,
    EDIT_NAME,
    EDIT_PHONE,
    EDIT_AGE,
    EDIT_COURSE
) = range(10)

def start(update: Update, context: CommandHandler):
    update.message.reply_text(f"<i>Salom, <b>{update.message.from_user.full_name}</b>👋</i>\n\nBotimizga xush kelibsiz!\n", parse_mode='HTML')
    return main_menu(update, context)

def main_menu(update, context):
    keyboard = [
        [KeyboardButton("➕ Ro'yxatdan o'tish"), KeyboardButton("🧾 Mening malumotlarim")],
        [KeyboardButton("📝 Malumotni tahrirlash"), KeyboardButton("⁉️ Yordam")]
    ]
    reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    update.message.reply_text("Asosiy menu", reply_markup=reply_markup)
    
    return MAIN_MENU
    
def main_menu_select(update, context):
    text = update.message.text 
    
    if text == "➕ Ro'yxatdan o'tish":
        return sing_in(update, context)
    
    elif text == "🧾 Mening malumotlarim":
        user = db.get_user(update.effective_user.id)
        
        if not user:
            update.message.reply_text("❌ Siz hali ro'yxatdan o'tmadingiz")
            return
        
        name, phone, age, course = db.get_data(update.effective_user.id)
        
        update.message.reply_text(
            (f"🧾 Malumotlaringiz: \n"
            f"{"-" * 45}\n"
            f"Ism: <b>{name}</b>\n"
            f"Telefon raqam: <b>{phone}</b>\n"
            f"Yosh: <b>{age}</b>\n"
            f"Yo'nalish: <b>{course}</b>\n"),
            parse_mode='HTML'
        )
    
    elif text == "📝 Malumotni tahrirlash":
        user = db.get_user(update.effective_user.id)
                
        if not user:
            update.message.reply_text("❌ Siz hali ro'yxatdan o'tmadingiz")
            return
        
        keyboard = [
            [KeyboardButton("👤 Ism va Familiya"), KeyboardButton("📞 Telefon raqam")],
            [KeyboardButton("🔢 Yosh"), KeyboardButton("#️⃣ Yo'nalish")],
            [KeyboardButton("⏪ Orqaga")]
        ]
        
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        
        update.message.reply_text("Qaysi malumotni o'zgartirmoqchisiz?", reply_markup=reply_markup)
    
        return EDIT_DATA  
    
    elif text == "⁉️ Yordam":
        update.message.reply_text(
            "ℹ️ <b>Bot bo'yicha yordam</b>\n"
            f"{'-' * 45}\n"
            "➕ <b>Ro'yxatdan o'tish</b> — ism, telefon raqam, yosh va yo'nalishingizni kiritib ro'yxatdan o'tasiz.\n\n"
            "🧾 <b>Mening malumotlarim</b> — kiritilgan malumotlaringizni ko'rasiz.\n\n"
            "📝 <b>Malumotni tahrirlash</b> — ism, telefon, yosh yoki yo'nalishingizni o'zgartirishingiz mumkin.\n\n"
            "Savollaringiz bo'lsa: @Javlon_06",
            parse_mode='HTML'
    )
        return main_menu(update, context)

def sing_in(update, context):
    user = db.get_user(update.effective_user.id)
    if user:
        update.message.reply_text("Kechirasiz siz ro'yxatdam o'tib bo'lgansiz! ")
        return

    update.message.reply_text("👤 Ism va familiya kiriting: ")
    return NAME

def get_name(update, context):
    context.user_data['name'] = update.message.text
    update.message.reply_text("📞 Telefon raqamingizni kiriting: ",
                              reply_markup=ReplyKeyboardMarkup(
                                  [[KeyboardButton("Raqamingizni yuboring", request_contact=True)]],
                                  resize_keyboard=True
                              ))
    return PHONE

def get_phone(update, context):
    context.user_data['phone'] = update.message.contact.phone_number
    update.message.reply_text("🔢 Yoshingizni kiriting: ")

    return AGE

def get_age(update, context):
    context.user_data['age'] = update.message.text
    update.message.reply_text("#️⃣ Yo'nalishingizni kiriting: ")

    return COURSE

def get_course(update, context):
    context.user_data['course'] = update.message.text

    db.add_user(
        update.effective_user.id,
        context.user_data['name'],
        context.user_data['phone'],
        context.user_data['age'],
        context.user_data['course']
    )

    update.message.reply_text("Ro'yxatdan muvofaqqiyatli o'tdingiz ✅")
    ConversationHandler.END
    return main_menu(update, context)

def edit_data(update, context):
    text = update.message.text
    
    if text == "👤 Ism va Familiya":
        update.message.reply_text("Yangi ism familiya kiriting")
        return EDIT_NAME
    
    elif text == "📞 Telefon raqam":
        update.message.reply_text("Yangi telefon raqam yuboring", reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Raqamni yuborish", request_contact=True)]], resize_keyboard=True
        ))
        return EDIT_PHONE

    elif text == "🔢 Yosh":
            update.message.reply_text("Yoshingizni kiriting")
            return EDIT_AGE

    elif text == "#️⃣ Yo'nalish":
                update.message.reply_text("Yangi yo'nalishni kiriting")
                return EDIT_COURSE
            
    elif text == "⏪ Orqaga":
        return main_menu(update, context)
    
def edit_name(update, context):
    name = update.message.text
    
    db.update_name(update.effective_user.id, name)
    update.message.reply_text("Ism va Familiya o'zgartirildi ✅")
    return main_menu(update, context)

def edit_phone(update, context):
    phone = update.message.contact.phone_number
    
    db.update_phone(update.effective_user.id, phone)
    update.message.reply_text("Telefon raqam o'zgartirildi ✅")
    return main_menu(update, context)

def edit_age(update, context):
    age = update.message.text
    
    db.update_age(update.effective_user.id, age)
    update.message.reply_text("Yoshingiz o'zgartirildi ✅")
    return main_menu(update, context)

def edit_course(update, context):
    course = update.message.text
    
    db.update_course(update.effective_user.id, course)
    update.message.reply_text("Yo'nalish o'zgartirildi ✅")
    return main_menu(update, context)
    
def main():
    set_bot(TOKEN)
    db.create_table()


    updater = Updater(TOKEN)
    dp = updater.dispatcher


    conv = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            MAIN_MENU: [MessageHandler(Filters.text, main_menu_select)],
            NAME: [MessageHandler(Filters.text, get_name)],
            PHONE: [MessageHandler(Filters.contact, get_phone)],
            AGE: [MessageHandler(Filters.text, get_age)],
            COURSE: [MessageHandler(Filters.text, get_course)],
            
            EDIT_DATA: [MessageHandler(Filters.text, edit_data)],
            EDIT_NAME: [MessageHandler(Filters.text, edit_name)],
            EDIT_PHONE: [MessageHandler(Filters.contact, edit_phone)],
            EDIT_AGE: [MessageHandler(Filters.text, edit_age)],
            EDIT_COURSE: [MessageHandler(Filters.text, edit_course)]
            

        },
        fallbacks=[]
    )

    dp.add_handler(conv)

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()