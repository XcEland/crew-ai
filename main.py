from crewai import Task, Crew, Process
from agents import data_collector, financial_analyst, report_writer

data_collector_task = Task(
    description='Use the Serper tool to find and summarize Tesla Inc. stock data from Yahoo Finance for the past month. Do not attempt to scrape the website directly.',
    agent=data_collector,
    expected_output='A summary of Tesla Inc. stock data for the past month from Yahoo Finance.'
)

financial_analyst_task = Task(
    description='Analyze the collected data and identify trends',
    agent=financial_analyst,
    expected_output='A detailed analysis of financial trends and insights'
)

report_writer_task = Task(
    description='Write a comprehensive report on the financial analysis',
    agent=report_writer,
    expected_output='A well-organized financial analysis report'
)

financial_crew = Crew(
    agents=[data_collector, financial_analyst, report_writer],
    tasks=[data_collector_task, financial_analyst_task, report_writer_task],
    process=Process.sequential
)

inputs = {
    'company_name': 'Tesla Inc.',
    'company_website': 'https://www.tesla.com/',
    'yahoo_finance': 'https://finance.yahoo.com/quote/TSLA'
}

if __name__ == "__main__":
    result = financial_crew.kickoff(inputs)
    print(result)
