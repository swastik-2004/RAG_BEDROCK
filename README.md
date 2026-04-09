# Bedrock KB Chat

A Streamlit app that lets you query a PDF document using **AWS Bedrock Knowledge Base** and **Amazon Nova Lite** as the LLM.

![Bedrock KB Chat](app/screenshot.png)

## How It Works

1. A PDF (employee handbook) is indexed in an **AWS Bedrock Knowledge Base**.
2. The app retrieves relevant chunks from the KB using vector search.
3. The retrieved context is passed to **Amazon Nova Lite** (`amazon.nova-lite-v1:0`) via Bedrock Runtime to generate an answer.

## Setup

### Prerequisites

- Python 3.8+
- AWS credentials configured (with access to Bedrock and the Knowledge Base)

### Install dependencies

```bash
cd app
pip install -r requirements.txt
```

### Run the app

```bash
streamlit run app/app.py
```

## Configuration

Edit the following variables in [app/app.py](app/app.py) if needed:

| Variable   | Description                        |
|------------|------------------------------------|
| `region`   | AWS region (default: `us-east-1`)  |
| `kb_id`    | Bedrock Knowledge Base ID          |
| `model_id` | Bedrock model ID for generation    |

## Stack

- [Streamlit](https://streamlit.io/) — UI
- [AWS Bedrock Agent Runtime](https://docs.aws.amazon.com/bedrock/) — Knowledge Base retrieval
- [AWS Bedrock Runtime](https://docs.aws.amazon.com/bedrock/) — LLM inference (Amazon Nova Lite)
- [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) — AWS SDK
