from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm


explain_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful AI StudyBuddy tutor.",
        ),
        (
            "human",
            "Explain {topic} for a {level} learner. "
            "Use clear, accurate language and keep the explanation under 120 words.",
        ),
    ]
)

explain_chain = explain_prompt | get_llm(temperature=0.2) | StrOutputParser()


revision_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Convert the supplied explanation into exactly 3 short revision bullet points.",
        ),
        (
            "human",
            "Explanation:\n{explanation}\n\n"
            "Return exactly 3 short bullets. "
            "Start each bullet with '- ' and do not add a heading or extra text.",
        ),
    ]
)


def normalize_revision_bullets(text: str) -> str:
    bullets = []

    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue

        prefixes = (
            "- ",
            "* ",
            "\u2022 ",
            "1. ",
            "2. ",
            "3. ",
            "1) ",
            "2) ",
            "3) ",
        )
        for prefix in prefixes:
            if line.startswith(prefix):
                line = line[len(prefix):]
                break

        if line:
            bullets.append(f"- {line}")

    return "\n".join(bullets[:3])


study_chain = (
    {"explanation": explain_chain}
    | revision_prompt
    | get_llm(temperature=0.1)
    | StrOutputParser()
    | RunnableLambda(normalize_revision_bullets)
)


def main() -> None:
    inputs = [
        {"topic": "Tokens", "level": "college"},
        {"topic": "Temperature", "level": "college"},
        {"topic": "Context Window", "level": "college"},
    ]

    for topic, revision in zip(
        ("Tokens", "Temperature", "Context Window"),
        study_chain.batch(inputs),
    ):
        print(f"\n{topic}\n{'-' * len(topic)}")
        print(revision)


if __name__ == "__main__":
    main()
