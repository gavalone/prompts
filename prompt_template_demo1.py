from langchain_core.prompts import PromptTemplate
import os

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
load_dotenv()

MODEL = os.getenv("OPENAI_API_MODEL")
llm = ChatOpenAI(model=MODEL)

prompt1 = PromptTemplate.from_file(
    "prompt_text1.jinja2",
    template_format="jinja2",
    encoding="utf-8"
)

sales = 70000

text = prompt1.format(
    name="Сергей",
    sales=sales,
    discount=sales > 60000
)

print(f"Исходный текст: {text}")

prompt2 = PromptTemplate.from_template(
    "Переведи полученный текст с русского на английский язык: {text}. Формат ответа: только переведенный текст."
)

chain = (
    prompt2
    | llm 
    | StrOutputParser()
)

result = chain.invoke({
    "text": text
})

print(result)