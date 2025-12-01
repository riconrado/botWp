import requests

class Waha:
    def __init__(self):
        self.__api_url = 'http://waha:3000'

    def send_message(self, chat_id, message):
        url = f'{self.__api_url}/api/sendText'

        headers = {
            'Content-Type': 'application/json',
        }
        payload = {
            'session': 'default',
            'chatId': chat_id,
            'text': message,
        }
        
        try:
            requests.post(
                url=url,
                json=payload,
                headers=headers,
            )

        except requests.RequestException as e:
            print(f"Error sending message to Waha: {e}")

    def get_history_messages(self, chat_id, limit):
        url = f'{self.__api_url}/api/default/chats/{chat_id}/messages?limit={limit}&downloadMedia=false'

        headers = {
            'Content-Type': 'application/json',
        }
        response = requests.get(
            url=url,
            headers=headers,)
        
        return response.json()

    def start_Typing(self, chat_id):
        url = f'{self.__api_url}/api/startTyping'

        headers = {
            'Content-Type': 'application/json',
        }
        payload = {
            'session': 'default',
            'chatId': chat_id
        }
        
        try:
            requests.post(
                url=url,
                json=payload,
                headers=headers,
            )

        except requests.RequestException as e:
            print(f"Error sending message to Waha: {e}")

    def stop_Typing(self, chat_id):
        url = f'{self.__api_url}/api/stopTyping'

        headers = {
            'Content-Type': 'application/json',
        }
        payload = {
            'session': 'default',
            'chatId': chat_id
        }
        
        try:
            requests.post(
                url=url,
                json=payload,
                headers=headers,
            )

        except requests.RequestException as e:
            print(f"Error sending message to Waha: {e}")
