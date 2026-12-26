from llm_client import(get_available_models,select_model,call_llm,build_messages)


model_name=select_model(get_available_models())

system_prompt=input("Enter system prompt :")
stream_status=input("Enter stream status (yes/no):")
stream_status=stream_status=="yes"

messages=[{"role":"system","content":system_prompt}]

while True:
    user_prompt=input("Enter the user prompt :")

    if user_prompt=="exit":
        break
    elif user_prompt=="clear":
        messages=messages[:1]
        continue
    elif user_prompt=="history":
        for message in messages:
            print(message)
        continue
    
    messages.append({"role":"user","content":user_prompt})

    answer=call_llm(model_name,messages,stream_status)
    print(answer)
    
    messages.append({"role":"assistant","content":answer})
    
