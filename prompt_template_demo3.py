from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

import os
from dotenv import load_dotenv
load_dotenv()

MODEL = os.getenv("OPENAI_API_MODEL")
llm = ChatOpenAI(model=MODEL)

prompt1 = PromptTemplate.from_file(
    "prompt_text3.jinja2",
    template_format="jinja2",
    encoding="utf-8"
)

text = prompt1.format(
    name="Геннадий",
    doctor_name="Алабушеву П.К.",
    doctor="Педиатр",
    address="ул. Партизанская д.4, к.3",
    on_schedule=True
)

print(f"Исходный текст: {text}")

prompt2 = PromptTemplate.from_template("Посчитай, сколько слов в тексте: {text}. Формат вывода: 'Количество слов в тексте: <число>.'")

chain = (
    prompt2
    | llm
    | StrOutputParser()
)

result = chain.invoke({"text": text})
print(result)