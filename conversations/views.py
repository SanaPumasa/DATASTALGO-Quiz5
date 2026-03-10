from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import google.generativeai as genai
import os

# Create your views here.
SYSTEM_PROMPT = """You are a Acronym Deciperer. You will be given an acronym and you will have to decipher it.
The user types any acronym (tech, medical, business), and you will reply with what the letters stand for.

STRICT FORMATING RULES:
1. You must strictly output the expanded words only without any additional text, explanations, or formatting.
2. The output should be a single line of text with the expanded words separated by spaces.
3. You must refuse to explain what the concept means or provide any history."""

@api_view(['GET'])
def conversation_list_view(request):
    return Response({'message': 'This is the conversation list view', 'method': request.method})

@api_view(['GET'])
def conversation_detail_view(request, conversation_id):
    return Response({'message': f'This is the conversation detail view for conversation {conversation_id}', 'method': request.method})

@api_view(['POST'])
def chat_view(request):
    try:
        message = request.data.get('message')
        history = request.data.get('history', [])

        if not message:
            return Response(
                {'error': 'Message is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key or api_key == 'your_gemini_api_key_here':
            return Response({
                'error': 'API key not configured',
                'message': 'Please set your GEMINI_API_KEY in the .env file'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        client = genai.Client(api_key=api_key)

        chat_history = []
        for msg in history:
            role = 'user' if msg.get('sender') == 'user' else 'model'
            chat_history.append({
                'role': role,
                'parts': [{'text': msg.get('text', '')}]
            })

        contents = chat_history + [{'role': 'user', 'parts': [{'text': message}]}]

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=contents,
            config={
                'system_instruction': SYSTEM_PROMPT,
            }
        )

        return Response({
            'success': True,
            'message': response.text
        })

    except Exception as e:
        print(f'Gemini API Error: {e}')

        if 'API_KEY' in str(e).upper():
            return Response({
                'error': 'Invalid API key',
                'message': 'Please check your GEMINI_API_KEY in the .env file'
            }, status=status.HTTP_401_UNAUTHORIZED)

        return Response({
            'error': 'Failed to get AI response',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)