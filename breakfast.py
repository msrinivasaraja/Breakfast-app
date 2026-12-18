import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def get_breakfast_ideas(llm: ChatOpenAI) -> str:
    prompt = (
        "You are a professional Nutritionist. "
        "Give me exactly 5 healthy breakfast ideas. "
        "Format: numbered 1 to 5, one line each, no preamble, no extra commentary."
    )
    response = llm.invoke(prompt)
    return response.content.strip()


def main() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set in the environment or .env file.")

    # Use a low-cost model matching your LangChain assignments (gpt-4o-mini / gpt-5-nano).
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    run_1 = get_breakfast_ideas(llm)
    run_2 = get_breakfast_ideas(llm)

    print("Run 1:")
    print(run_1)
    print("\nRun 2:")
    print(run_2)
    print("\nSame five across both runs?", run_1 == run_2)


if __name__ == "__main__":
    main()