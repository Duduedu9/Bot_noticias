import os
import requests
import schedule
import time
from dotenv import load_dotenv
from telegram import Bot
from telegram.error import TelegramError
import urllib.parse

# Carrega variáveis do .env
load_dotenv()

GNEWS_API_KEY = os.getenv("GNEWS_API_KEY")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

print("🔑 Configurações carregadas:")
print(f"GNEWS_API_KEY: {'OK' if GNEWS_API_KEY else 'FALTANDO'}")
print(f"TELEGRAM_TOKEN: {'OK' if TELEGRAM_TOKEN else 'FALTANDO'}")
print(f"TELEGRAM_CHAT_ID: {TELEGRAM_CHAT_ID}")

bot = Bot(token=TELEGRAM_TOKEN)


FILTROS = ["geopolítica", "tecnologia", "Bolsa", "Brasil"]



def pegar_noticias():
    print("\n⏰ Rodando tarefa de busca de notícias...")
    for termo in FILTROS:
        print(f"\n🔎 Buscando notícias sobre: {termo}")

        url = f"https://gnews.io/api/v4/search?q={termo}&lang=pt&country=br&max=1&apikey={GNEWS_API_KEY}"
        print(f"🌍 URL chamada: {url}")

        try:
            response = requests.get(url, timeout=10)
            print(f"📡 Status Code: {response.status_code}")

            if response.status_code == 200:
                data = response.json()
                print(f"📊 JSON retornado: {data}")

                if "articles" in data and len(data["articles"]) > 0:
                    noticia = data["articles"][0]
                    titulo = noticia.get("title", "Sem título")
                    descricao = noticia.get("description", "Sem descrição.")
                    link = noticia.get("url", "")

                  
                    mensagem = f"Título: {titulo}\n\nDescrição: {descricao}\n\nLink: {link}"
                    mensagem_codificada = urllib.parse.quote(mensagem)

                    print(f"✉️ Enviando mensagem para Telegram (URL encoded): {mensagem_codificada}")


                    url_telegram = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage?chat_id={TELEGRAM_CHAT_ID}&text={mensagem_codificada}"

                    response_telegram = requests.get(url_telegram)

                    if response_telegram.status_code == 200:
                        print("✅ Mensagem enviada com sucesso! (Teste URL)")
                    else:
                        print(f"❌ Erro ao enviar para Telegram: {response_telegram.text}")
                else:
                    print(f"⚠️ Nenhuma notícia encontrada para '{termo}'.")
            else:
                print("❌ Erro na API:", response.text)

        except Exception as e:
            print(f"🚨 Erro geral ao buscar '{termo}': {e}")

# Agenda para rodar a cada 1 minuto
schedule.every(1).minutes.do(pegar_noticias)

print("🤖 Bot de notícias iniciado! Aguardando tarefas...\n")

while True:
    schedule.run_pending()
    time.sleep(1)