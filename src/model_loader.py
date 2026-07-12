from functools import lru_cache
from pathlib import Path

from llama_cpp import Llama


MODEL_PATH = Path("models/model.gguf")


@lru_cache(maxsize=1)
def load_model() -> Llama:
    """
    Load and cache the local GGUF Llama model.

    Returns:
        The loaded Llama model.
    """

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Model not found. Place model.gguf inside the models folder."
        )

    return Llama(
        model_path=str(MODEL_PATH),
        n_ctx=2048,
        verbose=False,
    )