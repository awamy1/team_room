import json
from asgiref.sync import async_to_sync
from channels.generic.websocket import WebsocketConsumer

class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.room_group_name = 'test'

        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name,
            self.channel_name
        )

        self.accept()

    def receive(self, text_data):
        text_data_json = json.loads(text_data)

        message_text = text_data_json['message']

        room_id = text_data_json['room']
        user_id = text_data_json['user']


        # Lazy load models to avoid import issues
        from chat.models import Message
        from room.models import Room
        from accounts.models import User

        try:
            user = User.objects.get(id=user_id)
            room = Room.objects.get(id=room_id)
            print(user)
            print(room)
        except User.DoesNotExist:
            self.send(text_data=json.dumps({
                'error': f"User with id {user_id} does not exist."
            }))
            return
        except Room.DoesNotExist:
            self.send(text_data=json.dumps({
                'error': f"Room with id {room_id} does not exist."
            }))
            return

        message = Message.objects.create(title=message_text, room=room, member=user)
        image = user.image.url
        async_to_sync(self.channel_layer.group_send)(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message_text,
                'user': user.username,
                'image': image
            }
        )

    def chat_message(self, event):
        message = event['message']
        user = event['user']
        image = event['image']

        self.send(text_data=json.dumps({
            'type': 'chat',
            'message': message,
            'user': user,
            'image': image
            
        }))
