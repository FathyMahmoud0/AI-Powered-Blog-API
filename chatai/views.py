from django.shortcuts import render
from rest_framework.decorators import api_view,authentication_classes,permission_classes
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated,AllowAny
from django.views.generic import UpdateView,DetailView,DeleteView,ListView,CreateView

from langchain_ollama import OllamaLLM
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory

@api_view(['POST'])
# @authentication_classes([TokenAuthentication])
@permission_classes([AllowAny])
def chat_with_ai(request):
    # if request.method == 'GET':
    #     return Response({"info": 'Send a POST request with {"message": "your text"}'})
    
    user_message = request.data.get("message", "")
    
    if not user_message:
        return Response({"error": "No message provided."}, status=400)
    
    llm = OllamaLLM(model="llama2")
    
    prompt = ChatPromptTemplate.from_template(
        "important of them {input_user} ?"
    )
    
    # memory = ConversationBufferMemory()
    
    
    fromted_prompt = prompt.format_messages(input_user = user_message)

    # chain = LLMChain(llm = llm , prompt = prompt)
    
    
    response_text = ""
    
    for chunk in llm.stream(fromted_prompt):
        response_text += chunk
        print (chunk , end="" , flush=True)

    return Response({
        "user_message": user_message,
        "response" : response_text
    })
