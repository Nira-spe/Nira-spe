from datetime import datetime

def handle_command(message):
    msg = message.lower().strip()

    if msg in ["nira help", "!help"]:
        return (
            "NIRA COMMANDS\n"
            "• nira intro\n"
            "• nira joke\n"
            "• nira time\n"
            "• nira about\n"
        )

    if msg in ["nira intro"]:
        return "Hey! I'm NIRA. তোমাদের GC-এর friendly AI assistant!"

    if msg in ["nira joke"]:
        return "পড়তে বসলে ঘুম আসে, আর ঘুমাতে গেলে ভবিষ্যৎ চিন্তা আসে! 😂"

    if msg in ["nira time"]:
        return datetime.now().strftime("এখন সময় %I:%M %p")

    if msg in ["nira about"]:
        return "আমি NIRA! বাংলা, Banglish ও English বুঝতে পারি।"

    return None
