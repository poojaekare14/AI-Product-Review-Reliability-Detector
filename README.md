# AI Product Review Reliability Detector

An AI-powered application that analyzes e-commerce product reviews to identify exact duplicates, detect suspicious review patterns, and understand customer sentiment using LangChain and Groq LLMs.

## Overview

Online shopping platforms contain thousands of customer reviews. However, duplicate content, exaggerated opinions, and potentially misleading reviews can make it difficult for customers to make informed purchasing decisions.

The AI Product Review Reliability Detector helps users analyze product reviews through two independent AI-powered workflows: Review Reliability Analysis and Sentiment Analysis.

Users can manually enter a product name and multiple customer reviews to receive structured insights through an interactive Streamlit application.

## Problem Statement

Customers often find it difficult to distinguish genuine and useful product feedback from potentially misleading reviews.

This project addresses this problem by identifying repeated reviews, highlighting suspicious patterns, evaluating customer opinions, and summarizing overall product sentiment.

## Key Features

- **Exact Duplicate Detection:** Identifies repeated customer reviews using Python.
- **Suspicious Pattern Analysis:** Highlights exaggerated language and potentially misleading review patterns.
- **Reliability Assessment:** Generates a qualitative HIGH, MEDIUM, or LOW reliability level.
- **Sentiment Classification:** Classifies overall customer sentiment as Positive, Negative, Mixed, or Neutral.
- **Positive Feedback Extraction:** Identifies important positive customer experiences.
- **Negative Feedback Extraction:** Highlights negative customer experiences.
- **Complaint Identification:** Summarizes major product-related complaints.
- **Parallel AI Processing:** Executes reliability and sentiment analysis independently using LangChain RunnableParallel.
- **Interactive Dashboard:** Displays structured analysis results through Streamlit.

## Project Workflow

1. User enters the product name.
2. User provides multiple customer reviews.
3. Python validates the input.
4. Python identifies exact duplicate reviews.
5. LangChain PromptTemplates prepare inputs for AI analysis.
6. RunnableParallel executes two independent workflows:
   - Reliability Analysis
   - Sentiment Analysis
7. Groq LLM generates the analysis.
8. StrOutputParser processes model responses.
9. RunnableLambda converts the sentiment JSON response into a Python dictionary.
10. Streamlit displays the final analysis.

## System Architecture

```text
              User Input
                   |
                   v
           Streamlit Frontend
                   |
                   v
            Input Validation
                   |
                   v
        Exact Duplicate Detection
                   |
                   v
            RunnableParallel
               /       \
              /         \
             v           v
       Reliability     Sentiment
         Prompt         Prompt
             |           |
             v           v
          Groq LLM    Groq LLM
             |           |
             v           v
       Reliability    Sentiment
         Analysis      Analysis
              \         /
               \       /
                v     v
            Output Processing
                   |
                   v
           Streamlit Dashboard
```

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM Provider | Groq |
| LLM Model | GPT-OSS-120B |
| Framework | LangChain |
| Prompt Engineering | PromptTemplate |
| Parallel Execution | RunnableParallel |
| Output Parsing | StrOutputParser |
| Custom Processing | RunnableLambda |
| Data Processing | JSON, Python |
| Environment Management | python-dotenv |
| Deployment | Streamlit Community Cloud |
| Version Control | Git, GitHub |

## LangChain Concepts Implemented

- **PromptTemplate:** Creates structured prompts for reliability and sentiment analysis.
- **StrOutputParser:** Extracts text responses from the language model.
- **RunnableParallel:** Executes two independent analysis chains concurrently.
- **RunnableLambda:** Applies custom Python processing to the combined results.
- **LCEL:** Connects prompts, models, and output parsers into runnable workflows.

## Project Structure

```text
AI-Product-Review-Reliability-Detector/
│
├── app.py
│   └── Streamlit frontend
│
├── backend.py
│   └── LangChain and Groq implementation
│
├── requirements.txt
│   └── Project dependencies
│
├── .gitignore
│   └── Excluded files
│
└── README.md
    └── Project documentation
```


## Challenges & Solutions

During the development of this project, I encountered several technical challenges and implemented solutions to improve the application's functionality and reliability.

| Challenges | Solutions |
|---|---|
| **Identifying Duplicate Reviews:** Repeated reviews can influence the overall perception of a product. | Implemented Python-based exact duplicate detection to identify identical customer reviews before AI analysis. |
| **Performing Multiple Analyses:** Reliability and sentiment analysis require different evaluation approaches. | Used LangChain `RunnableParallel` to execute two independent LLM chains for reliability and sentiment analysis. |
| **Handling LLM Responses:** Getting structured and consistent outputs from the language model was challenging. | Used `PromptTemplate`, `StrOutputParser`, and JSON parsing to process and organize model responses. |
| **Resolving API Errors:** Encountered API authentication and configuration issues during deployment. | Verified API key configuration, updated backend key-loading logic, and configured Streamlit Cloud secrets correctly. |
| **Integrating Backend with Frontend:** Connecting LangChain analysis results with the Streamlit dashboard. | Developed a separate backend module and integrated its analysis function into the Streamlit frontend. |
| **Cloud Deployment:** Ensuring the application worked correctly after deploying it to Streamlit Community Cloud. | Managed project dependencies through `requirements.txt` and deployed the application using GitHub integration. |
## Author

**Pooja Ekare**

Bachelor of Technology – Information Technology

**Areas of Interest:** Machine Learning | Generative AI | Natural Language Processing | LangChain

GitHub: https://github.com/poojaekare14

---

If you find this project useful, consider giving the repository a star!
