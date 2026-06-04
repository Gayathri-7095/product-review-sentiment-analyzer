import streamlit as st
import json

from prompt import template
from model import llm
from parser import ReviewOutput

st.set_page_config(
    page_title="Product Review Analyzer",
    page_icon="⭐"
)

st.title("🛍️ Product Review Sentiment Analyzer")

review = st.text_area(
    "Enter Product Review",
    height=200
)

if st.button("Analyze Review"):

    if review.strip() == "":
        st.warning("Please enter a review.")
    else:

        with st.spinner("Analyzing Review..."):

            try:
                prompt = template.format(review=review)

                response = llm.invoke(prompt)

                result_dict = json.loads(response.content)

                result = ReviewOutput(**result_dict)

                st.success("Analysis Completed")

                st.subheader("Analysis Result")

                st.write(
                    f"**Sentiment:** {result.sentiment}"
                )

                st.write(
                    f"**Sentiment Score:** {result.sentiment_score}"
                )

                st.write("**Key Points:**")

                for point in result.key_points:
                    st.write(f"• {point}")

                st.write("**Summary:**")
                st.write(result.summary)

                st.subheader("Raw JSON Output")
                st.json(result.model_dump())

            except json.JSONDecodeError:
                st.error(
                    "Model returned invalid JSON."
                )

            except Exception as e:
                st.error(
                    f"Error: {str(e)}"
                )