from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv
load_dotenv()

MODEL = os.getenv("OPENAI_API_MODEL")

llm = ChatOpenAI(model=MODEL)

prompt1 = PromptTemplate.from_file(
    "prompt_text2.jinja2",
    template_format="jinja2",
    encoding="utf-8"
)

text = prompt1.format(
    female=True,
    name="Олеся",
    flag=False
)

print(f"Исходный текст: {text}")

prompt2 = PromptTemplate.from_template("Переведи текст с русского на немецкий язык: {text}")

chain = (
    prompt2
    | llm
    | StrOutputParser()
) 

result = chain.invoke({"text": text})
print(result)