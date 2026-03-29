from django.shortcuts import render
from rest_framework import viewsets
import ollama

from chat.models import Conversation, Message
from chat.serializers import ConversationSerializer, MessageSerializer

def chat_ui(request):
    return render(request, 'chat/index.html')

class ConversationViewSet(viewsets.ModelViewSet):
    queryset = Conversation.objects.all()
    serializer_class = ConversationSerializer

class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer

    def perform_create(self, serializer):
        user_message = serializer.save(sent_by_user=True)
        
        conversation = user_message.conversation
        past_messages = conversation.messages.order_by('timestamp')
        
        messages_for_ollama = []
        for msg in past_messages:
            role = 'user' if msg.sent_by_user else 'assistant'
            messages_for_ollama.append({'role': role, 'content': msg.text})

        try:
            # Reverted to Typhoon2 8B as VRAM has been freed by the user
            response = ollama.chat(model='scb10x/llama3.1-typhoon2-8b-instruct', messages=messages_for_ollama)
            bot_text = response['message']['content']
        except Exception as e:
            bot_text = f"Error connecting to Ollama: {str(e)}"

        Message.objects.create(
            conversation=conversation,
            sent_by_user=False,
            text=bot_text
        )