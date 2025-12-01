import time
import random

from flask import Flask, request, jsonify
from services.waha import Waha
from bot.ai_bot import AiBot

app = Flask(__name__)


@app.route('/chatbot/webhook/', methods=['GET','POST'])
def webhook():

    if request.method == "GET":
        return "WhatsApp Echo Bot is ready!!"

    data = request.get_json()
    
    print(f'EVENTO RECEBIDO: {data}', flush=True)

    waha = Waha()

    aiBot = AiBot()

    chat_id = data['payload']['from']
    mensagem = data['payload']['body']
    is_group = '@g.us' in chat_id
    is_status = 'status@broadcast' in chat_id

    if is_group or is_status:
        return jsonify({'status': 'success', 'message':'Mensagem de grupo/status ignorada'}), 200
    

    print(f'chat_id: {chat_id}, mensagem: {mensagem}', {is_status}, {is_group}, flush=True)

    waha.start_Typing(chat_id)

    historico = waha.get_history_messages(chat_id, 10)
    time.sleep(random.randint(1, 10))

    resposta = aiBot.invoke(history_messages=historico,pergunta=mensagem)
    # resposta = "Resposta Automática !"
    waha.send_message(chat_id=chat_id, message=resposta)

    waha.stop_Typing(chat_id)

    return jsonify({'status': 'success'}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)