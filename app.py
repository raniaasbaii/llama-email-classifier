import pandas as pd
import streamlit as st

from src.classifier import classify_email
from src.evaluation import evaluate_predictions


st.set_page_config(
    page_title="Local Llama Email Classifier",
    page_icon="📧",
    layout="wide",
)


st.title("📧 Local Llama Email Classifier")

st.write(
    """
    Classify emails locally using a GGUF Llama model.

    Available categories:

    - Priority
    - Updates
    - Promotions
    """
)


single_email_tab, batch_tab = st.tabs(
    [
        "Single Email",
        "Batch Classification",
    ]
)


with single_email_tab:

    st.subheader(
        "Classify one email"
    )

    email_text = st.text_area(
        "Paste the email content:",
        height=250,
        placeholder=(
            "Subject: Weekly report\n\n"
            "Your weekly activity report "
            "is now available."
        ),
    )

    if st.button(
        "Classify Email"
    ):

        if not email_text.strip():

            st.warning(
                "Please enter an email."
            )

        else:

            with st.spinner(
                "Classifying..."
            ):

                prediction = classify_email(
                    email_text
                )

            st.success(
                f"Predicted category: "
                f"{prediction}"
            )


with batch_tab:

    st.subheader(
        "Classify a CSV file"
    )

    st.write(
        """
        The CSV file must contain:

        `email_content`

        It may also contain:

        `expected_category`
        """
    )

    uploaded_file = st.file_uploader(
        "Upload an email CSV file",
        type=["csv"],
    )

    if uploaded_file is not None:

        emails_df = pd.read_csv(
            uploaded_file
        )

        st.write(
            "CSV preview:"
        )

        st.dataframe(
            emails_df.head()
        )

        if (
            "email_content"
            not in emails_df.columns
        ):

            st.error(
                "The CSV file must contain "
                "an 'email_content' column."
            )

        elif st.button(
            "Classify All Emails"
        ):

            predictions = []

            progress_bar = st.progress(
                0
            )

            total_emails = len(
                emails_df
            )

            for index, email_text in enumerate(
                emails_df[
                    "email_content"
                ]
            ):

                prediction = classify_email(
                    email_text
                )

                predictions.append(
                    prediction
                )

                progress = (
                    index + 1
                ) / total_emails

                progress_bar.progress(
                    progress
                )

            emails_df[
                "predicted_category"
            ] = predictions

            st.success(
                "Classification completed."
            )

            st.dataframe(
                emails_df
            )

            csv_data = (
                emails_df
                .to_csv(
                    index=False
                )
                .encode(
                    "utf-8"
                )
            )

            st.download_button(
                label=(
                    "Download Predictions"
                ),
                data=csv_data,
                file_name=(
                    "classified_emails.csv"
                ),
                mime="text/csv",
            )

            if (
                "expected_category"
                in emails_df.columns
            ):

                results = (
                    evaluate_predictions(
                        true_labels=(
                            emails_df[
                                "expected_category"
                            ]
                        ),
                        predicted_labels=(
                            emails_df[
                                "predicted_category"
                            ]
                        ),
                    )
                )

                st.subheader(
                    "Evaluation Results"
                )

                st.metric(
                    label="Accuracy",
                    value=(
                        f"{results['accuracy']:.2%}"
                    ),
                )

                st.text(
                    results[
                        "classification_report"
                    ]
                )

                st.write(
                    "Confusion matrix:"
                )

                st.dataframe(
                    results[
                        "confusion_matrix"
                    ]
                )