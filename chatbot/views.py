from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .nltk_chatbot import IPCOMChatbot
import json

# Instancia global del chatbot (se carga una sola vez)
chatbot = IPCOMChatbot()


def chat_view(request):
    """Vista que renderiza la página del chat"""
    return render(request, 'chatbot/chat.html')


@csrf_exempt
@require_http_methods(["POST"])
def chat_api(request):
    """API endpoint que procesa los mensajes del chat"""
    try:
        # Parsear JSON del request
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()

        # Validar que haya mensaje
        if not user_message:
            return JsonResponse({
                'error': 'Mensaje vacío',
                'response': 'Por favor escribe un mensaje.'
            }, status=400)

        # Obtener respuesta del chatbot
        bot_response = chatbot.get_response(user_message)

        # Retornar respuesta en formato JSON
        return JsonResponse({
            'response': bot_response,
            'user_message': user_message,
            'status': 'success'
        })

    except json.JSONDecodeError:
        return JsonResponse({
            'error': 'JSON inválido',
            'response': 'Error procesando tu mensaje.'
        }, status=400)

    except Exception as e:
        return JsonResponse({
            'error': str(e),
            'response': 'Error interno del servidor.'
        }, status=500)
