from crewai import Agent
from tools import search_tool, scrape_tool
from dotenv import load_dotenv
import os

load_dotenv()
apikey = os.getenv("WATSONX_APIKEY")
base_url = os.getenv("WATSONX_URL")
projId = os.getenv("WATSONX_PROJECT_ID")
from crewai import LLM

custom_llm = LLM(
    model=os.getenv("MODEL"),
    base_url=base_url,
    project_id=projId,
    max_tokens=15000,
    temperature=0.7,
    top_p=1,
    seed=3
)

data_collector = Agent(
    role='Data Collector',
    goal='Collect accurate and up-to-date financial data',
    backstory='You are an expert in gathering financial data from various sources.',
    tools=[scrape_tool, search_tool],
    verbose=True,
    allow_delegation=True,
    llm=custom_llm
)

financial_analyst = Agent(
    role='Financial Analyst',
    goal='Analyze financial data and provide insights',
    backstory='You are a seasoned financial analyst with years of experience in interpreting market trends.',
    verbose=True,
    allow_delegation=True,
    tools=[scrape_tool, search_tool],
    llm=custom_llm
)

report_writer = Agent(
    role='Report Writer',
    goal='Compile findings into a comprehensive report',
    backstory='You are skilled at creating clear and concise financial reports.',
    llm=custom_llm
)
