from llama_cpp import LlamaGrammar

from src.model_loader import load_model
from src.prompts import EMAIL_CLASSIFICATION_PROMPT


VALID_CATEGORIES = [
    "Priority",
    "Updates",
    "Promotions",
]


CATEGORY_GRAMMAR = LlamaGrammar.from_string(
    """
    root ::= "A" | "B" | "C"
    """
)
CATEGORY_MAPPING = {
    "A": "Priority",
    "B": "Updates",
    "C": "Promotions",
}

def extract_category(model_output: str) -> str:
    """
    Extract a valid category from the model output.
    """

    for category in VALID_CATEGORIES:
        if category.lower() in model_output.lower():
            return category

    return "Unknown"


def classify_email(email_text: str) -> str:
    """
    Classify an email as Priority, Updates, or Promotions.
    """

    if not email_text or not email_text.strip():
        raise ValueError("Email text cannot be empty.")

    full_prompt = EMAIL_CLASSIFICATION_PROMPT.format(
        email=email_text
    )

    model = load_model()

    output = model(
        full_prompt,
        max_tokens=5,
        temperature=0,
        grammar=CATEGORY_GRAMMAR,
        stream=False,
    )

    raw_result = (
        output["choices"][0]["text"]
        .strip()
    )

    print("RAW OUTPUT:", repr(raw_result))

    
    return CATEGORY_MAPPING.get(
        raw_result,
        "Unknown",
    )