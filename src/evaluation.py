from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)


def evaluate_predictions(
    true_labels,
    predicted_labels,
):
    """
    Evaluate email classification predictions.

    Args:
        true_labels: Correct email categories.
        predicted_labels: Categories predicted by the model.

    Returns:
        Dictionary containing evaluation results.
    """

    accuracy = accuracy_score(
        true_labels,
        predicted_labels,
    )

    report = classification_report(
        true_labels,
        predicted_labels,
        zero_division=0,
    )

    matrix = confusion_matrix(
        true_labels,
        predicted_labels,
        labels=[
            "Priority",
            "Updates",
            "Promotions",
        ],
    )

    return {
        "accuracy": accuracy,
        "classification_report": report,
        "confusion_matrix": matrix,
    }