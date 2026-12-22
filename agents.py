from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate#this is to create chains
from langchain_core.output_parsers import StrOutputParser
from tools import web_search , scrape_url #tools which we need to use is imported

from dotenv import load_dotenv
import os

load_dotenv(override=True)

print("KEY:", (os.getenv("OPENAI_API_KEY") or "NOT FOUND")[:8])
print("URL:", os.getenv("OPENAI_BASE_URL"))
print("MODEL:", os.getenv("MODEL_NAME"))

#model setup 
llm = model=ChatOpenAI(
    model=os.getenv("MODEL_NAME"),
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
    temperature=0,
)


#1st agent 
#this is for searching
def build_search_agent():
    return create_agent(
        model = llm,
        tools= [web_search]
    )

#2nd agent 
#this is for scraping
def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url]
    )


#writer chain 
#this to give us all detyails and write a full report
#topic-here whatever topic on which research should be done will be given
#research-here the contents gathered using the tools will be given
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()#here when we invoke writer_chain we pass the topi and the content generated using the tools to this chain,then writer prompt will return us the content generated in the required format,thrn its given to the llm model,then those outputs are showed in a better way by strOutputParser.

#critic_chain 
#similarly we have critic chain.Then in this critic_prompt we actua;lly giev the prompt of how the answer should be and also we pass the report when we invoke the critic chain.Then we give the format of how the answer should be. 
#the report we get from the writer chain will be passed in the critic_chain.
critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()
#so when we need the structured report of the reserach we invoke the writer chain.
#We have different kind of messages  like system message,human message,tool message etc,Thses are the messages we pass when we give the prompt.