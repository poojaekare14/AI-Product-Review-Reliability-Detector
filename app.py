
import streamlit as st
import pandas as pd
import re
from backend import analyze_product_reviews

# Page configuration
st.set_page_config(
    page_title="AI Product Review Reliability Detector",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: #101522;
    color: #F4F5FA;
}
.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}
[data-testid="stSidebar"] {
    background: #171E2F;
    border-right: 1px solid #303D58;
}
.hero {
    background: linear-gradient(120deg, #202B42, #30264A);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #414568;
    margin-bottom: 25px;
}
.hero h1 {
    color: #C3F28C;
    font-size: 34px;
}
.hero p {
    color: #C4CAD8;
    font-size: 15px;
}
.panel {
    background: #192337;
    border: 1px solid #303D58;
    border-radius: 15px;
    padding: 20px;
    min-height: 250px;
}
.metric-card {
    background: #192337;
    border: 1px solid #303D58;
    border-radius: 12px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🔍 Review Analyzer")
st.sidebar.caption("AI PRODUCT REVIEW INTELLIGENCE")
st.sidebar.divider()

product = st.sidebar.text_input(
    "Product Name",
    placeholder="Enter product name"
)

reviews = st.sidebar.text_area(
    "Customer Reviews",
    placeholder="Enter one review per line...",
    height=250
)

analyze = st.sidebar.button(
    "Analyze Reviews",
    use_container_width=True
)

st.sidebar.divider()
st.sidebar.caption("Powered by Python, LangChain and Groq")


# Project title
st.markdown("""
<div class="hero">
    <h1>AI Product Review Reliability Detector</h1>
    <p>
    An intelligent application that analyzes customer reviews,
    identifies suspicious patterns and understands customer sentiment.
    </p>
</div>
""", unsafe_allow_html=True)


# Problem statement
st.markdown("## 📌 Problem Statement")

st.write("""
E-commerce platforms contain thousands of customer reviews.
However, duplicate, biased and potentially misleading reviews
can make it difficult for customers to identify genuine product
experiences and make informed purchasing decisions.

This project uses Large Language Models and LangChain to analyze
customer reviews, identify suspicious patterns, detect exact
duplicates and summarize positive and negative customer opinions.
""")

# Project objectives
with st.expander("🎯 Project Objectives"):
    st.markdown("""
    - Analyze manually entered product reviews.
    - Identify exact duplicate reviews using Python.
    - Detect potentially suspicious review patterns.
    - Classify overall customer sentiment.
    - Extract positive and negative feedback.
    - Identify major customer complaints.
    - Present insights through an interactive dashboard.
    """)

st.divider()


# Analysis section
st.markdown("## 🔎 Product Review Analysis")

if not analyze:
    st.info(
        "Enter a product name and customer reviews in the sidebar "
        "to start the analysis."
    )

if analyze:

    if not product.strip() or not reviews.strip():
        st.warning("Please enter both product name and customer reviews.")

    else:
        with st.spinner("Analyzing customer reviews..."):

            try:
                result = analyze_product_reviews(product, reviews)

                reliability = result["reliability_analysis"]
                sentiment = result["sentiment_analysis"]

                positive = sentiment.get("positive_feedback", [])
                negative = sentiment.get("negative_feedback", [])
                complaints = sentiment.get("main_complaints", [])

                overall = sentiment.get("overall_sentiment", "Unknown")

                match = re.search(
                    r"\b(HIGH|MEDIUM|LOW)\b",
                    reliability,
                    re.IGNORECASE
                )

                reliability_level = (
                    match.group(1).upper() if match else "N/A"
                )

                review_count = len([
                    line for line in reviews.splitlines()
                    if line.strip()
                ])

                st.markdown(f"### 📊 Analysis Results: {product}")

                # Metrics
                c1, c2, c3, c4 = st.columns(4)

                c1.metric("Total Reviews", review_count)
                c2.metric("Reliability", reliability_level)
                c3.metric("Positive Feedback", len(positive))
                c4.metric("Negative Feedback", len(negative))

                st.divider()

                # Side-by-side analysis
                st.markdown("### 📋 Reliability & Sentiment Overview")

                left, right = st.columns(2, gap="large")

                with left:
                    st.markdown(
                        '<div class="panel">'
                        '<h3>🛡️ Reliability Analysis</h3>',
                        unsafe_allow_html=True
                    )

                    if reliability_level == "HIGH":
                        st.success("HIGH Reliability")
                    elif reliability_level == "MEDIUM":
                        st.warning("MEDIUM Reliability")
                    elif reliability_level == "LOW":
                        st.error("LOW Reliability")
                    else:
                        st.info("Reliability assessment unavailable")

                    st.write(reliability)
                    st.markdown("</div>", unsafe_allow_html=True)

                with right:
                    st.markdown(
                        '<div class="panel">'
                        '<h3>💬 Sentiment Analysis</h3>',
                        unsafe_allow_html=True
                    )

                    st.metric("Overall Sentiment", overall)

                    st.markdown("**🟢 Positive Feedback**")
                    if positive:
                        for item in positive:
                            st.write("•", item)
                    else:
                        st.caption("No positive feedback identified.")

                    st.markdown("**🔴 Negative Feedback**")
                    if negative:
                        for item in negative:
                            st.write("•", item)
                    else:
                        st.caption("No negative feedback identified.")

                    st.markdown("</div>", unsafe_allow_html=True)

                st.divider()

                # Sentiment visualization
                st.markdown("### 📈 Customer Sentiment Insights")

                chart_data = pd.DataFrame({
                    "Sentiment": ["Positive", "Negative"],
                    "Count": [len(positive), len(negative)]
                })

                chart_col, complaint_col = st.columns(2)

                with chart_col:
                    st.markdown("#### Sentiment Distribution")
                    st.bar_chart(
                        chart_data.set_index("Sentiment")
                    )

                with complaint_col:
                    st.markdown("#### Main Customer Complaints")

                    if complaints:
                        for item in complaints:
                            st.warning(item)
                    else:
                        st.info("No major complaints identified.")

                st.divider()

                # Complete report
                st.markdown("### 📄 Detailed Analysis")

                with st.expander("View Complete Reliability Report"):
                    st.write(reliability)

                with st.expander("View Complete Sentiment Report"):
                    st.json(sentiment)

            except Exception as e:
                st.error(f"Analysis failed: {e}")


# Project information
st.divider()

st.markdown("## 🛠️ Project Information")

info1, info2, info3 = st.columns(3)

info1.markdown("**Technologies**")
info1.write("Python, Streamlit, LangChain, Groq")

info2.markdown("**AI Components**")
info2.write("LLM, Prompt Templates, LCEL, RunnableParallel")

info3.markdown("**Input Method**")
info3.write("Manual customer review input")

st.divider()

st.caption(
    "AI Product Review Reliability Detector | "
    "Developed using Python, LangChain and Groq"
)
