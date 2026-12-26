from llm_client import (call_llm,get_available_models,select_model,build_messages)
import requests

try:
    system_prompt=input("Enter system prompt :")
    user_prompt=input("enter user prompt :")
    stream_status=input("Enter stream status (yes/no) :")
    stream_status=stream_status=="yes"
    responce=call_llm(select_model(get_available_models()),build_messages(system_prompt,user_prompt),stream_status)

except requests.exceptions.ConnectionError:
    print("connection error")
except requests.exceptions.Timeout:
    print("Time out Error")
except requests.exceptions.HTTPError as e:
    print("HTTP error",e)
