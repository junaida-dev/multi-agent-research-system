from agents import build_reader_agent , build_search_agent , writer_chain , critic_chain #importing all the agents and the tools from the agents.py file

def run_research_pipeline(topic : str) -> dict:

    state = {}#this will save the ouput of each agent so the next agent can use it,thats saved in this dictioanry,shared state .

    #search agent working 
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_agent = build_search_agent()#here we build the search agent which we created in agents.py
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })#then here we invoke the search_agent with user message and instructions
    state["search_results"] = search_result['messages'][-1].content#then in the state we store the last output of that builder agent

    print("\n search result ",state['search_results'])#as state results we store in the state the last message.

    #step 2 - reader agent 
    print("\n"+" ="*50)
    print("step 2 - Reader agent is scraping top resources ...")
    print("="*50)

    reader_agent = build_reader_agent()#then here we build the reader agent
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })#then we call the reader agent with user messages and instructions along with the topic. The content scraped by beautifulsoup tool around last 800 words will be saved in the state as scraped content.

    state['scraped_content'] = reader_result['messages'][-1].content

    print("\nscraped content: \n", state['scraped_content'])

    #step 3 - writer chain 

    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report ...")
    print("="*50)
#now to the writer chain we pass both the states saved as search results and detailed scraped content.
    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })
#then we invoke the writer chain where we pass the topic on which reserach is conducted adn the reserach combined which contains the results stored in the state of other two agents.
    print("\n Final Report\n",state['report'])

    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)
#then here we invoke the critic chain where we pass the state of the writing chain which is saved as report.
    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")#this is to get input from the user
    run_research_pipeline(topic)#it was inside this function we wrote the entire pipeline of how it should work,so we are passing topic here