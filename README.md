# Local Llama Email Classifier

A local email classification application built with Python, `llama-cpp-python`, a GGUF Llama model, and Streamlit.

The application classifies emails into three categories:

- Priority
- Updates
- Promotions

It supports both single-email classification and batch classification from a CSV file.

## Features

- Runs a GGUF Llama model locally
- Uses few-shot prompt engineering
- Uses grammar-constrained generation
- Classifies individual emails
- Classifies multiple emails from a CSV file
- Calculates accuracy, precision, recall, and F1-score
- Displays a confusion matrix
- Provides a Streamlit web interface
- Allows users to download prediction results as a CSV file

## Project Structure

```text
llama-email-classifier/
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── email_categories_data.csv
├── models/
│   └── model.gguf
├── outputs/
└── src/
    ├── __init__.py
    ├── batch_processing.py
    ├── classifier.py
    ├── evaluation.py
    ├── model_loader.py
    └── prompts.py