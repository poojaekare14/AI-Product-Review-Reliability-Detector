
import streamlit as st
import pandas as pd
import re
from backend import analyze_product_reviews

# Page Configuration
st.set_page_config(
    page_title="AI Product Review Reliability Detector",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {background:#101522; color:#F4F5FA;}
.block-container {max-width:1450px; padding-top:2rem;}
[data-testid="stSidebar"] {background:#171E2F;}

.hero {
    background:linear-gradient(120deg,#202B42,#30264A);
    padding:25px; border-radius:16px; margin-bottom:20px;
}
.hero h1 {color:#C3F28C; font-size:34px;}
.hero p {color:#E0E5F0; font-size:16px;}

[data-testid="stWidgetLabel"] p {
    color:white !important; font-size:17px !important;
    font-weight:700 !important;
}

.stTextInput input, .stTextArea textarea {
    background:#F4F6FC !important;
    color:#172033 !important;
    font-size:16px !important;
    border:2px solid #8290AC !important;
    border-radius:9px !important;
}

.stTextArea textarea {line-height:1.8 !important;}

.stButton button {
    background:#C3F28C !important;
    color:#172033 !important;
    font-weight:700 !important;
    min-height:45px;
}

.panel {
    background:#192337; border:1px solid #53617D;
    border-radius:12px; padding:18px;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🔍 Review Analyzer")
st.sidebar.caption("AI PRODUCT REVIEW INTELLIGENCE")
st.sidebar.divider()
st.sidebar.write("Analyze product reviews using Python, LangChain and Groq.")
st.sidebar.caption("Manual Review Analysis")


# Header
st.markdown("""
<div class="hero">
<h1>AI Product Review Reliability Detector</h1>
<p>Analyze customer reviews, identify suspicious patterns,
detect exact duplicates and understand customer sentiment.</p>
</div>
""", unsafe_allow_html=True)


# Problem Statement
st.markdown("## 📌 Problem Statement")
st.write("""
Duplicate, biased and potentially misleading e-commerce reviews
can make purchasing decisions difficult. This application uses
LLMs and Python to analyze review reliability and customer sentiment.
""")

with st.expander("🎯 Project Objectives"):
    st.markdown("""
    - Detect exact duplicate reviews.
    - Identify potentially suspicious patterns.
    - Analyze customer sentiment.
    - Extract positive and negative feedback.
    - Identify major customer complaints.
    """)


# Main Input Section
st.divider()
st.markdown("## 📝 Enter Product Details")

product = st.text_input(
    "Product Name",
    placeholder="Example: boAt Airdopes 141"
)

reviews = st.text_area(
    "Customer Reviews (one review per line)",
    placeholder="Enter customer reviews here...",
    height=250
)

review_list = [r.strip() for r in reviews.splitlines() if r.strip()]
st.caption(f"Total reviews entered: {len(review_list)}")

analyze = st.button("🔍 Analyze Reviews", use_container_width=True)


# Analysis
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
                level = match.group(1).upper() if match else "N/A"

                st.divider()
                st.markdown(f"## 📊 Analysis Results: {product}")

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Total Reviews", len(review_list))
                c2.metric("Reliability", level)
                c3.metric("Positive Feedback", len(positive))
                c4.metric("Negative Feedback", len(negative))

                st.divider()
                st.markdown("### 📋 Reliability & Sentiment Overview")

                left, right = st.columns(2, gap="large")

                with left:
                    st.markdown('<div class="panel"><h3>🛡️ Reliability Analysis</h3>',
                                unsafe_allow_html=True)
                    if level == "HIGH":
                        st.success(level + " Reliability")
                    elif level == "MEDIUM":
                        st.warning(level + " Reliability")
                    elif level == "LOW":
                        st.error(level + " Reliability")
                    else:
                        st.info("Assessment unavailable")
                    st.write(reliability)
                    st.markdown("</div>", unsafe_allow_html=True)

                with right:
                    st.markdown('<div class="panel"><h3>💬 Sentiment Analysis</h3>',
                                unsafe_allow_html=True)
                    st.metric("Overall Sentiment", overall)

                    st.markdown("**🟢 Positive Feedback**")
                    for item in positive:
                        st.write("•", item)
                    if not positive:
                        st.caption("No positive feedback identified.")

                    st.markdown("**🔴 Negative Feedback**")
                    for item in negative:
                        st.write("•", item)
                    if not negative:
                        st.caption("No negative feedback identified.")
                    st.markdown("</div>", unsafe_allow_html=True)

                st.divider()
                st.markdown("### 📈 Customer Sentiment Insights")

                chart, complaints_col = st.columns(2)

                with chart:
                    data = pd.DataFrame({
                        "Sentiment": ["Positive", "Negative"],
                        "Count": [len(positive), len(negative)]
                    })
                    st.bar_chart(data.set_index("Sentiment"))

                with complaints_col:
                    st.markdown("#### Main Customer Complaints")
                    if complaints:
                        for item in complaints:
                            st.warning(item)
                    else:
                        st.info("No major complaints identified.")

                with st.expander("📄 Complete Reliability Report"):
                    st.write(reliability)

                with st.expander("📄 Complete Sentiment Report"):
                    st.json(sentiment)

                st.caption(
                    "Reliability levels are AI-generated indicators, "
                    "not proof that reviews are fake or genuine."
                )

            except Exception as e:
                st.error(f"Analysis failed: {e}")


# Project Information
st.divider()
st.markdown("## 🛠️ Project Information")

a, b, c = st.columns(3)
a.write("**Technologies**")
a.write("Python, Streamlit, LangChain, Groq")
b.write("**AI Components**")
b.write("LLM, Prompt Templates, LCEL, RunnableParallel")
c.write("**Input Method**")
c.write("Manual Customer Reviews")

st.divider()
st.caption("AI Product Review Reliability Detector | Python • LangChain • Groq")
