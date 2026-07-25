import streamlit as st
from classifier import classify_request
from workflow import execute_workflow
from logger import log_request

st.set_page_config(
    page_title="Incoming Request Processing Workflow",
    page_icon="",
    layout="wide"
)

st.title("AI Incoming Request Processing Workflow")
st.markdown(
    "Automatically classify customer requests, execute workflows, and maintain an audit log."
)

st.subheader("Enter Customer Request")
customer_request = st.text_area(
    "Customer Request",
    height=150,
)

analyze = st.button(
    "Analyze Request",
    use_container_width=True
)

if analyze:
    result = classify_request(customer_request)

    request_type = result["request_type"]
    urgency = result["urgency"]
    reason = result["reason"]

    actions = execute_workflow(request_type)
    log_request(
        customer_request,
        request_type,
        urgency,
        reason,
        actions
    )
    st.success("Request saved successfully!")

    st.subheader("Classification Result")

    st.write("**Request Type:**", request_type)
    st.write("**Urgency:**", urgency)
    st.write("**Reason:**", reason)

    st.subheader("Actions Performed")

    for action in actions:
        st.write("✅", action)