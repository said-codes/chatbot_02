"""
Chatbot IPCOM usando NLTK (Natural Language Toolkit)
Profesional, estable y fácil de mantener
"""
import nltk
import random
import string
from nltk.tokenize import word_tokenize
from nltk.stem import SnowballStemmer

# Descargar recursos necesarios de NLTK
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

class IPCOMChatbot:
    """
    Chatbot basado en matching de patrones con NLTK
    Usa stemming para mejor comprensión del lenguaje
    """

    def __init__(self):
        """Inicializar el chatbot con su base de conocimiento"""
        # Stemmer en español para reducir palabras a su raíz
        # Ejemplo: "corriendo" -> "corr"
        self.stemmer = SnowballStemmer('spanish')

        # Base de conocimiento organizada por categorías
        self.knowledge_base = {
            'saludo': {
                'patterns': ['hola', 'buenas', 'buenos días', 'buenas tardes', 'buenas noches', 'hi', 'hello', 'qué tal', 'saludos'],
                'responses': [
                    '¡Hola! Bienvenido a IPCOM. ¿En qué puedo ayudarte?',
                    '¡Buenas! Soy tu asistente virtual de IPCOM.',
                    '¡Hola! Estoy aquí para resolver tus dudas sobre nuestros servicios.'
                ]
            },
            'servicios': {
                'patterns': ['servicio', 'servicios', 'producto', 'productos', 'ofrecen', 'hacen', 'qué hacen', 'qué venden', 'qué tienen'],
                'responses': [
                    'IPCOM ofrece soluciones de comunicación unificada: voz, datos, mensajería, chatbots y voicebots.',
                    'Somos expertos en comunicaciones empresariales e inteligencia artificial.',
                    'Desarrollamos chatbots, voicebots y soluciones de contact center con IA.'
                ]
            },
            'precio': {
                'patterns': ['precio', 'precios', 'costo', 'cuesta', 'valor', 'plan', 'planes', 'cuánto', 'cuanto', 'tarifa', 'tarifas'],
                'responses': [
                    'Nuestros planes inician desde $50,000 COP. ¿Te gustaría una cotización personalizada?',
                    'Los precios varían según tus necesidades específicas. ¿Cuántos usuarios necesitas?',
                    'Tenemos planes flexibles para empresas de todos los tamaños. Déjame tus datos y te contactamos.'
                ]
            },
            'horario': {
                'patterns': ['horario', 'hora', 'atienden', 'abren', 'cierran', 'disponibilidad', 'cuándo', 'cuando', 'horas'],
                'responses': [
                    'Atendemos de Lunes a Viernes de 8:00 am a 6:00 pm.',
                    'Nuestro horario es de 8am a 6pm en días hábiles.',
                    'Estamos disponibles de Lunes a Viernes en horario comercial (8am - 6pm).'
                ]
            },
            'contacto': {
                'patterns': ['contacto', 'teléfono', 'telefono', 'email', 'correo', 'llamar', 'ubicación', 'ubicacion', 'dónde', 'donde', 'dirección', 'direccion'],
                'responses': [
                    'Escríbenos a info@ipcom.ai o visita www.ipcom.ai',
                    'Puedes llamarnos al +57 (1) 123 4567 en Bogotá.',
                    'Visita nuestra página web: https://ipcom.ai para más información.'
                ]
            },
            'agradecimiento': {
                'patterns': ['gracias', 'thank', 'agradezco', 'te agradezco', 'muchas gracias', 'te lo agradezco'],
                'responses': [
                    '¡De nada! ¿Hay algo más en lo que pueda ayudarte?',
                    '¡Con gusto! Estoy aquí para servirte.',
                    '¡Excelente! Que tengas un gran día.'
                ]
            },
            'despedida': {
                'patterns': ['adios', 'adiós', 'bye', 'hasta luego', 'chao', 'nos vemos', 'hasta pronto', 'hasta la próxima'],
                'responses': [
                    '¡Hasta pronto! Gracias por contactar a IPCOM.',
                    '¡Que tengas un excelente día!',
                    '¡Gracias por escribirnos! Estamos para servirte.'
                ]
            },
            'ia': {
                'patterns': ['ia', 'inteligencia artificial', 'chatbot', 'bot', 'cómo funciona', 'como funciona', 'automatización', 'automatizacion'],
                'responses': [
                    '¡Exacto! Soy un chatbot diseñado para ayudarte. IPCOM crea soluciones con IA.',
                    'Usamos IA para automatizar la atención al cliente. ¿Te interesa saber más?',
                    'IPCOM se especializa en chatbots y voicebots con inteligencia artificial para empresas.'
                ]
            }
        }

    def preprocess(self, text):
        """
        Preprocesa el texto del usuario:
        1. Convierte a minúsculas
        2. Tokeniza (separa en palabras)
        3. Remueve puntuación
        4. Aplica stemming (reduce a raíz)
        """
        # Convertir a minúsculas
        text = text.lower()

        # Tokenizar en palabras
        tokens = word_tokenize(text, language='spanish')

        # Limpiar puntuación y aplicar stemming
        clean_tokens = []
        for token in tokens:
            if token not in string.punctuation:
                # Stemming: "corriendo" -> "corr"
                stemmed = self.stemmer.stem(token)
                clean_tokens.append(stemmed)

        return clean_tokens

    def get_response(self, user_input):
        """
        Obtiene la mejor respuesta para el input del usuario

        Algoritmo:
        1. Preprocesar el mensaje del usuario
        2. Comparar con patrones de cada categoría
        3. Calcular score basado en coincidencias
        4. Retornar respuesta de la categoría con mayor score
        """
        # Preprocesar entrada del usuario
        user_tokens = self.preprocess(user_input)

        if not user_tokens:
            return "No entendí tu mensaje. ¿Puedes escribirlo de otra forma?"

        # Buscar la mejor coincidencia
        best_category = None
        max_score = 0

        for category, data in self.knowledge_base.items():
            score = 0

            # Comparar con cada patrón de la categoría
            for pattern in data['patterns']:
                pattern_tokens = self.preprocess(pattern)

                # Calcular coincidencias (tokens en común)
                common_tokens = set(user_tokens) & set(pattern_tokens)
                score += len(common_tokens)

            # Actualizar si encontramos mejor score
            if score > max_score:
                max_score = score
                best_category = category

        # Si hay coincidencia, retornar respuesta aleatoria de esa categoría
        if max_score > 0 and best_category:
            return random.choice(self.knowledge_base[best_category]['responses'])

        # Respuesta por defecto si no hay coincidencia
        return "No estoy seguro de entender. ¿Puedes reformular tu pregunta o contactarnos directamente en info@ipcom.ai?"


def test_chatbot():
    """Función de prueba del chatbot"""
    print("=" * 60)
    print("🤖 PROBANDO CHATBOT IPCOM CON NLTK")
    print("=" * 60)

    chatbot = IPCOMChatbot()

    test_messages = [
        "Hola",
        "¿Qué servicios ofrecen?",
        "¿Cuánto cuesta?",
        "¿Cuál es su horario?",
        "¿Cómo los contacto?",
        "Gracias",
        "Adiós",
        "¿Qué es inteligencia artificial?",
        "hola buenas tardes"
    ]

    print("\n🧪 Pruebas:")
    print("-" * 60)

    for message in test_messages:
        response = chatbot.get_response(message)
        print(f"👤 Usuario: {message}")
        print(f"🤖 Bot: {response}")
        print("-" * 60)

    print("\n✅ Chatbot listo para usar")


if __name__ == '__main__':
    test_chatbot()
