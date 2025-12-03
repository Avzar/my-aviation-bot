import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ←←←←←←←←←←←←←←←←←←←←←←←←
# ВСТАВЬ СВОЙ ТОКЕН СЮДА
TOKEN = "8328939564:AAG7i6Nswm3O0Fol0S3rM76mBeyhYwcYxkE"
# ←←←←←←←←←←←←←←←←←←←←←←←←

def get_data(icao):
    try:
        r = requests.get(f"https://aviationweather.gov/api/data/metar?ids={icao}&format=raw&taf=true", timeout=12)
        weather = r.text.strip() or "METAR/TAF не найден"
    except:
        weather = "Ошибка METAR/TAF"
    try:
        r = requests.get(f"https://api.faa.gov/notams?locations={icao}&format=json", timeout=12, verify=False)
        notams = r.json().get("notams", [])
        notam_text = "Активных NOTAM нет" if not notams else "\n".join([f"• {n['text'][:200]}..." for n in notams[:5]])
    except:
        notam_text = "NOTAM недоступны"
    return weather, notam_text

async def start(update: Update, context):
    await update.message.reply_text("Привет!\nНапиши ICAO (UAAA, EGLL OMDB) — пришлю METAR/TAF + NOTAM")

async def handle(update: Update, context):
    code = update.message.text.strip().upper()
    if len(code) == 4 and code.isalpha():
        w, n = get_data(code)
        await update.message.reply_text(f"{w}\n\n{n}")
    else:
        await update.message.reply_text("Напиши ICAO-код из 4 букв")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

print("Авиабот запущен на Replit!")
app.run_polling()
