#                                          <-------------USHBU BO'LIMNI AI YOZDI-------------->



import requests, os, hashlib

PROFILE_FLAG_FILE = "profile_setup.flag"

def set_bot(TOKEN):
    token_hash = hashlib.sha256(TOKEN.encode()).hexdigest()
    saved_hash = None
    
    if os.path.exists('profile_setup.flag'):
        with open('profile_setup.flag', "r") as f:
            saved_hash = f.read().strip()

    # Agar token o'zgarmagan bo'lsa — hech narsa qilmaymiz
    if saved_hash == token_hash:
        print("Profil allaqachon sozlangan, o'tkazib yuborildi.")
        return

    # Token yangi yoki o'zgargan — profilni sozlaymiz
    print("Bot profili sozlanmoqda...")
    
    resp1 = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/setMyName",
        json={"name": "Student Manager Bot"}
    )
    
    print("Name:", resp1.json())

    resp2 = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/setMyDescription",
                json={"short_description": "Ushbu telegram bot orqali talabalar o'z ma'lumotlarini saqlashi, ko'rishi va tahrirlashi mumkin"}
    )
    
    print("Description:", resp2.json())
    
    resp3 = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/setMyShortDescription",
        json={"short_description": "Ushbu telegram bot orqali talabalar o'z ma'lumotlarini saqlashi, ko'rishi va tahrirlashi mumkin"}
    )
    
    print("Short description:", resp3.json())

    with open("bot_rasm.jpg", "rb") as photo_file:
        resp4 = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/setMyProfilePhoto",
            data={"photo": '{"type": "static", "photo": "attach://bot_photo"}'},
            files={"bot_photo": photo_file}
        )
    print("Profile photo:", resp4.json())
    
    # Yangi hash'ni saqlaymiz
    with open(PROFILE_FLAG_FILE, "w") as f:
        f.write(token_hash)

    print("Profil muvaffaqiyatli sozlandi.")
    