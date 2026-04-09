import streamlit as st
import boto3
import json
import os
from dotenv import load_dotenv

load_dotenv()

st.title("Bedrock KB Chat")

region = os.getenv("AWS_REGION", "us-east-1")
kb_id = os.getenv("KB_ID")
model_id = os.getenv("MODEL_ID", "amazon.nova-lite-v1:0")

question = st.text_input("Ask a question")

if st.button("Ask"):
    try:
        # Step 1: Retrieve from Knowledge Base
        agent_client = boto3.client("bedrock-agent-runtime", region_name=region)
        retrieval = agent_client.retrieve(
            knowledgeBaseId=kb_id,
            retrievalQuery={"text": question},
            retrievalConfiguration={"vectorSearchConfiguration": {"numberOfResults": 5}},
        )

        chunks = retrieval.get("retrievalResults", [])
        if not chunks:
            st.warning("No relevant content found in the document.")
        else:
            context = "\n\n".join(c["content"]["text"] for c in chunks)

            # Step 2: Generate answer using the context
            runtime = boto3.client("bedrock-runtime", region_name=region)
            prompt = f"""Use the following document excerpts to answer the question.

Document excerpts:
{context}

Question: {question}

Answer:"""

            body = json.dumps({
                "messages": [{"role": "user", "content": [{"text": prompt}]}],
                "inferenceConfig": {"maxTokens": 512, "temperature": 0},
            })

            response = runtime.invoke_model(modelId=model_id, body=body)
            result = json.loads(response["body"].read())
            answer = result["output"]["message"]["content"][0]["text"]

            st.subheader("Answer")
            st.write(answer)

    except Exception as e:
        st.error(str(e))
