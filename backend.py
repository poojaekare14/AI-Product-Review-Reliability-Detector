import os
import json

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableLambda


# ==========================================
# 1. GROQ API CONFIGURATION
# ==========================================

load_dotenv()

# First, read Streamlit Cloud Secrets
API_KEY = None

try:
    import streamlit as st
    API_KEY = st.secrets.get("GROQ_API_KEY")
except Exception:
    API_KEY = None

# If Streamlit Secret is unavailable, use local .env
if not API_KEY:
    API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError(
        "Groq API key not found. "
        "Configure GROQ_API_KEY in Streamlit Secrets or .env."
    )

API_KEY = API_KEY.strip()

# Initialize Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=API_KEY,
    temperature=0
)

parser = StrOutputParser()


# ==========================================
# 2. RELIABILITY ANALYSIS PROMPT
# ==========================================

reliability_prompt = PromptTemplate(
    input_variables=[
        "product_name",
        "reviews",
        "duplicate_info"
    ],
    template="""
You are an e-commerce review reliability analyst.

Product: {product_name}

Customer Reviews:
{reviews}

Exact Duplicate Information:
{duplicate_info}

Analyze the reviews and provide only these 4 points:

1. Duplicate Reviews: Mention exact duplicates, or "None detected".
2. Suspicious Patterns: Mention specific suspicious indicators, or "None identified".
3. Positive/Negative Signals: Briefly mention relevant observations.
4. Reliability Level: HIGH, MEDIUM, or LOW with one short reason.

Rules:
- Use only evidence from the supplied reviews.
- Do not assume a negative review is fake.
- Do not call reviews fake without strong evidence.
- Consider the number of reviews and available evidence.
- Keep each point to one short sentence.
- Do not repeat information.
- Return a concise result.
"""
)


# ==========================================
# 3. SENTIMENT ANALYSIS PROMPT
# ==========================================

sentiment_prompt = PromptTemplate(
    input_variables=[
        "product_name",
        "reviews"
    ],
    template="""
Analyze customer sentiment for this product.

Product: {product_name}

Reviews:
{reviews}

Return ONLY valid JSON in this format:

{{
    "overall_sentiment": "Positive/Negative/Mixed/Neutral",
    "positive_feedback": ["Maximum 2 short points"],
    "negative_feedback": ["Maximum 2 short points"],
    "main_complaints": ["Maximum 2 short points"]
}}

Rules:
- Use only information present in the reviews.
- Identify actual customer opinions.
- Do not invent features or complaints.
- Avoid repeating the same information.
- Keep each point short and clear.
- If no feedback exists for a category, return an empty list.
- Return valid JSON only.
"""
)


# ==========================================
# 4. CREATE INDIVIDUAL CHAINS
# ==========================================

reliability_chain = reliability_prompt | llm | parser

sentiment_chain = sentiment_prompt | llm | parser


# ==========================================
# 5. EXACT DUPLICATE DETECTION
# ==========================================

def find_duplicates(reviews):

    review_list = [
        review.strip()
        for review in reviews.strip().split("\n")
        if review.strip()
    ]

    seen = set()
    duplicates = []

    for review in review_list:

        # Remove Review 1:, Review 2:, etc.
        if ":" in review:
            review_text = review.split(":", 1)[1].strip()
        else:
            review_text = review.strip()

        if review_text in seen:
            duplicates.append(review)

        else:
            seen.add(review_text)

    return duplicates


def format_duplicates(duplicates):

    if not duplicates:
        return "No exact duplicate reviews found."

    return "\n".join(duplicates)


# ==========================================
# 6. PARALLEL WORKFLOW
# ==========================================

combined_chain = RunnableParallel({
    "reliability_analysis": reliability_chain,
    "sentiment_analysis": sentiment_chain
})


# ==========================================
# 7. CONVERT OUTPUT INTO PYTHON DICTIONARY
# ==========================================

def convert_to_dict(result):

    reliability_text = str(
        result["reliability_analysis"]
    )

    sentiment_text = str(
        result["sentiment_analysis"]
    )

    # Remove JSON markdown formatting if present
    sentiment_text = (
        sentiment_text
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    try:
        sentiment_data = json.loads(sentiment_text)

    except json.JSONDecodeError:

        sentiment_data = {
            "parsing_error": "Invalid JSON response.",
            "raw_output": sentiment_text
        }

    return {
        "reliability_analysis": reliability_text,
        "sentiment_analysis": sentiment_data
    }


final_chain = combined_chain | RunnableLambda(convert_to_dict)


# ==========================================
# 8. INPUT VALIDATION
# ==========================================

def validate_input(product_name, reviews):

    if not product_name or not product_name.strip():
        return "Error: Please enter a product name."

    if not reviews or not reviews.strip():
        return "Error: Please enter customer reviews."

    review_list = [
        review.strip()
        for review in reviews.strip().split("\n")
        if review.strip()
    ]

    if len(review_list) < 2:
        return "Error: Please enter at least 2 reviews."

    return "Input is valid."


# ==========================================
# 9. MAIN ANALYSIS FUNCTION
# ==========================================

def analyze_product_reviews(product_name, reviews):

    validation = validate_input(product_name, reviews)

    if validation != "Input is valid.":
        return validation

    duplicates = find_duplicates(reviews)

    duplicate_info = format_duplicates(duplicates)

    result = final_chain.invoke({
        "product_name": product_name,
        "reviews": reviews,
        "duplicate_info": duplicate_info
    })

    return result
