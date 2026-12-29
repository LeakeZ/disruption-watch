import ollama
from pydantic import ValidationError

from models import DisruptionEvent


def build_prompt(text: str) -> str:
    return f"""Extract one supply-chain disruption event from the article.

Choose an integer severity based on the stated impact.
1 = Minimal or no reported operational impact.
2 = Minor local delay with operations continuing.
3 = Significant delays or a temporary halt at one site.
4 = Indefinite shutdown or widespread supply losses.
5 = Sustained collapse of supply across multiple markets.

For each of company, location, commodity and date, use null if the text doesn't state it.
Use YYYY-MM-DD for exact dates and null for relative dates.
For evidence, copy evidence_quote word for word from the article.

Article:
{text}"""


def extract(text: str) -> DisruptionEvent:
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[{"role": "user", "content": build_prompt(text)}],
        format=DisruptionEvent.model_json_schema(),
        options={"temperature": 0},
    )
    return DisruptionEvent.model_validate_json(response.message.content)


if __name__ == "__main__":
    with open("snippets.txt", encoding="utf-8") as file:
        snippets = [part.strip() for part in file.read().split("\n\n") if part.strip()]

    print(f"Found {len(snippets)} snippets")

    if len(snippets) != 5:
        raise ValueError("Expected 5 snippets separated by blank lines")

    successes = 0

    for number, snippet in enumerate(snippets, start=1):
        try:
            event = extract(snippet)
            print("OK", number, event)
            successes += 1

        except ValidationError as e:
            print("FAIL", number, e)

    print(f"{successes} of {len(snippets)} valid")
