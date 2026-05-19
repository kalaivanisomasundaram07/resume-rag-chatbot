from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from utils.prompts import analysis_prompt
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

def analyze_resume(resume_text, job_role):

    prompt = PromptTemplate(
        input_variables=["resume", "job_role"],
        template=analysis_prompt
    )

    chain = prompt | llm

    response = chain.invoke({
        "resume": resume_text,
        "job_role": job_role
    })

    return response.content