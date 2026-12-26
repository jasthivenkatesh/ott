import requests
import json
from typing import Any
base_url="http://127.0.0.1:11434"

model_url=f"{base_url}/api/tags"
chat_url=f"{base_url}/api/chat"

def get_available_models():
    responce=requests.get(url=model_url)
    data=responce.json()
    models_available=[]
    for model in data["models"]:
        models_available.append(model["name"])
    return models_available

def build_messages(system_prompt:str, user_prompt:str):
    return [{"role":'system',"content":system_prompt},{"role":"user","content":user_prompt}]




def call_llm(
    model: str,
    messages: list[dict[str,any]],
    stream: bool = False,
    output_format: str | dict | None = None,
    options: dict | None = None,
    tools: list[dict] | None = None,
    return_raw: bool = False
) -> str | dict:

    if stream and (tools is not None or return_raw):
        raise ValueError(
            "Streaming tools and raw streaming are not supported yet"
        )

    payload = {
        "model": model,
        "messages": messages,
        "stream": stream
    }

    if output_format is not None:
        payload["format"] = output_format

    if options is not None:
        payload["options"] = options

    if tools is not None:
        payload["tools"] = tools

    with requests.post(
        url=chat_url,
        json=payload,
        stream=stream,
        timeout=(5, 120)
    ) as response:

        response.raise_for_status()

        if stream:

            full_response = []

            for line in response.iter_lines():

                if not line:
                    continue

                data = json.loads(line)

                content = data["message"]["content"]

                print(content, end="", flush=True)

                full_response.append(content)

            return "".join(full_response)

        data = response.json()

        if return_raw:
            return data

        return data["message"]["content"]


def select_model(models:list):
    for model in models:
        print(model)
    model=input("Enter model name :")
    while model not in models:
        model=input("Enter a valid available model :")
    return model

if __name__=="__main__":
    print(get_available_models())
    messages=build_messages("your a calculator","what is 2*10")
    print(call_llm(select_model(get_available_models()),messages,False))



