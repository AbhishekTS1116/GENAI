import os
from langchain_groq  import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.6,
               )

parsers = StrOutputParser()

prompt_template_name = PromptTemplate(
    input_variables = ['cuisine'],
    template = "I want to open a restaurant for {cuisine} food, suggest a fancy name for this, just the name only."
)

name_chain = prompt_template_name | llm | parsers


prompt_template_items = PromptTemplate(
    input_variables = ['restaurant_name'],
    template = "Suggest some menu items for {restaurant_name}.Only Return the items and it should be comma seperated list."
)

items_chain = prompt_template_items | llm | parsers


def generate_rest_name_and_items(cuisine):
    restaurant_name = name_chain.invoke({"cuisine" : cuisine})
    menu_items = items_chain.invoke({"restaurant_name":restaurant_name})
    return {
        'restaurant_name': restaurant_name,
        'menu_items': menu_items
    }



