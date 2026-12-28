import sys

from langchain_core.messages import HumanMessage

from agents.data_agent import data_agent

EXAMPLES = {
    "sql": "What are the different payment methods in our database, and how many payments used each one?",
    "etl": "I want to extract the data from the API endpoint 'https://pokeapi.co/api/v2/pokemon' and save it to data/extract folder in csv format",
}


def final_answer(result) -> str:
    """Pull the readable answer out of a sub-agent's result."""
    if isinstance(result, dict):
        if result.get("final_answer"):
            return result["final_answer"]
        if result.get("messages"):
            return result["messages"][-1].content
    return getattr(result, "content", str(result))


def run(question: str) -> None:
    print(f"Question: {question}\n")

    response = data_agent.invoke(
        {"messages": [HumanMessage(content=question)], "route_response": ""}
    )

    print(f"Route: {response['route_response']}")
    print(f"Answer:\n{final_answer(response['messages'][-1])}")


if __name__ == "__main__":
    # Usage:
    #   python main.py               -> SQL example
    #   python main.py etl           -> ETL example
    #   python main.py "your question"
    args = sys.argv[1:]

    if not args:
        question = EXAMPLES["sql"]
    elif len(args) == 1 and args[0] in EXAMPLES:
        question = EXAMPLES[args[0]]
    else:
        question = " ".join(args)

    run(question)
