from langchain.tools import tool 
import requests#this is for the tool
from bs4 import BeautifulSoup
from tavily import TavilyClient#this is also for tool
import os 
from dotenv import load_dotenv
from rich import print#to print in a better way.
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))#this si to get the tavily client

@tool#this is addeed to convert the function we have written to the tool thta can be used
def web_search(query : str) -> str:
    """Search the web for recent and reliable information on a topic . Returns Titles , URLs and snippets."""
    #the doc string we havewritten above tells the llm model the decsrition of this tool which helps the model to actually understand what this tool does,so they can be called by the llm model.
    results = tavily.search(query=query,max_results=5)#we get results from the tavily serach which is a mximum of 5 results.

    out = []#in this we stores all the results

    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )#in the list we append title,url and content(maximum of 300)
    
    return "\n----\n".join(out)

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"#here we are giving try and except to handle if url is not loaded.