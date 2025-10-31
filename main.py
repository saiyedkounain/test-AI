from langchain_core.messages import HumanMessage  #high level framework for ai applications
from langchain_openai import ChatOpenAI # allows us to use OpenAI within langchain and langgraph
from langchain.tools import tool
from langchain.agents import create_agent  #complex framework used to build ai agents
from dotenv import load_dotenv # dotenv module is used to load the secret key from .env file thats 

load_dotenv() 

def main():
    model = ChatOpenAI(temperature=0)

    tools=[]
    agent_executor = create_agent(model, tools) #creat react agent is a prebuilt ai agent that uses some model and some tools that we are goinf to pass as a fuction

    print("Welcome! How may i assist you today? Type 'quit' to exit")
    print('I can perform basic calculations and chat wtih you')


    while True:
        userInput = input("\nYou: ").strip()

        if(userInput == "quit"):
            break

        print("\n CalGPT: ", end="")
        for chunk in agent_executor.stream(
            {"messages" : [HumanMessage(content=userInput)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for msg in chunk["agent"]["messages"]:
                    print(msg.content, end="")
            print()

if __name__ == '__main__':
    main()



