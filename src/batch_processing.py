from pathlib import Path

import pandas as pd

from src.classifier import classify_email


def classify_email_dataset(
    input_path: str,
    output_path: str,
) -> pd.DataFrame:
    """
    Classify all emails in a CSV file.

    Args:
        input_path: Path to the input CSV file.
        output_path: Path where the classified CSV will be saved.

    Returns:
        DataFrame containing the original data and predictions.
    """

    # Load the CSV file
    emails_df = pd.read_csv(input_path)

    # Check that the required column exists
    if "email_content" not in emails_df.columns:
        raise ValueError(
            "The CSV file must contain an 'email_content' column."
        )

    # Classify every email
    predictions = []

    for email_text in emails_df["email_content"]:
        prediction = classify_email(email_text)
        predictions.append(prediction)

    # Add predictions as a new column
    emails_df["predicted_category"] = predictions

    # Create the output folder if needed
    output_file = Path(output_path)
    output_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Save the new CSV
    emails_df.to_csv(
        output_file,
        index=False,
    )

    return emails_df