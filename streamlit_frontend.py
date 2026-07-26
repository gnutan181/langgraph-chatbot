import streamlit as st
from langraph_backend import chatbot
# from langchain_core import (HumanMessage)
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage,
    ToolMessage,
)
# st.session_state -> dict 
# message_history = []
CONFIG = {'configurable':{'thread_id' : 'thread-1'}}
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# message = {'role','assistant','content':'Hi'}
#we are loading the conversation history

for message in  st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])
user_input = st.chat_input('Type here')        
if user_input:
    st.session_state['message_history'].append({'role':'user','content':user_input})
    with st.chat_message('user'):
        st.text(user_input)


    # response = chatbot.invoke({'messages':[HumanMessage(content=user_input)]},config ={'configurable':{'thread_id' : 'thread-1'}})
    # # print('AI',)    
    # ai_message =response['messages'][-1].content
    #   
    with st.chat_message('assitant') :
      ai_message = st.write_stream(
             message_chunk.content for message_chunk,metadata in chatbot.stream({
    'messages': [HumanMessage(content=user_input)],
    
}, config = {'configurable':{'thread_id' : 'thread_1'}},
stream_mode ='messages')
        )  
        
    st.session_state['message_history'].append({'role':'assistant','content':ai_message})  
 

