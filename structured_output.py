from ollama import chat,ResponseError
from schema import Product,SupportTicket
from pydantic import ValidationError
from llm_client import call_llm
import requests

try :
    responce=chat(model="llama3.2",
                  messages=[{"role":"system","contant":"Extract product information from user input."},{"role":"user","contant":"Product ID is 101. We have 2 laptops priced at 5000 each. Category is Electronics."}],
                  format=Product.model_json_schema(),
                  options={"temperature":0})
    content=responce.message.content
    product=Product.model_validate_json(content)
    print(product)
    print(type(product))
    print("Product:", product.product_name)
    print("Total amount:", product.total_amount())

except ValidationError as e:
    print(e)

prompt=input("Enter the prompt:")
try :
    responce=call_llm(model="llama3.2",messages=[{"role":"system","content":"you are a customer support ticket extraction system."},{"role":"user","content":prompt}],stream=False,format=SupportTicket.model_json_schema(),options={"temperature":0})
    contant=responce
    supportticket=SupportTicket.model_validate_json(contant)
    print(supportticket)
    print(type(supportticket))
    print(supportticket.customer_name)
    print(supportticket.platform)
    print(supportticket.issue)
    print(supportticket.priority)
    print(supportticket.summary)
    print(supportticket.recommended_actions)
except ValidationError as e:
    print("validadation error:",e)
except ResponseError as e:
    print("request exception",e)
