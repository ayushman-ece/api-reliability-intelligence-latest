import json

import pandas as pd
import plotly.express as px
import streamlit as st

from api_tester import test_endpoint


st.set_page_config(
    page_title="API Reliability Intelligence",
    page_icon="🌐",
    layout="wide"
)


st.title("🌐 API Testing & Reliability Intelligence")

st.caption(
    "Test REST API endpoints, measure response times "
    "and monitor HTTP reliability."
)


# Session history
if "api_history" not in st.session_state:
    st.session_state.api_history = []


# Sidebar
st.sidebar.header("API Configuration")

url = st.sidebar.text_input(
    "API Endpoint URL",
    placeholder="https://httpbin.org/get"
)

method = st.sidebar.selectbox(
    "HTTP Method",
    ["GET", "POST"]
)

timeout = st.sidebar.slider(
    "Timeout (seconds)",
    min_value=2,
    max_value=30,
    value=10
)


payload = None

if method == "POST":

    payload_text = st.sidebar.text_area(
        "JSON Request Body",
        value='{"name": "Ayushman", "project": "API Testing"}',
        height=120
    )

    try:
        payload = json.loads(payload_text)

        if not isinstance(payload, dict):
            st.sidebar.error("JSON body must be an object.")
            st.stop()

    except json.JSONDecodeError:
        st.sidebar.error("Invalid JSON request body.")
        st.stop()


st.sidebar.divider()

if st.sidebar.button(
    "▶ Test API",
    type="primary",
    use_container_width=True
):

    if not url.strip():

        st.sidebar.error("Enter an API endpoint URL.")

    else:

        with st.spinner("Testing API endpoint..."):

            try:
                result = test_endpoint(
                    url=url,
                    method=method,
                    payload=payload,
                    timeout=timeout
                )

                st.session_state.api_history.append(result)

                st.session_state.latest_result = result

            except ValueError as error:
                st.sidebar.error(str(error))


# Latest result
st.header("Latest API Test")

if "latest_result" in st.session_state:

    latest = st.session_state.latest_result

    if latest["Success"]:
        st.success(
            f"API responded successfully: HTTP {latest['Status Code']}"
        )
    else:
        st.error(
            f"API test failed: {latest['Result']}"
        )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Status Code",
        latest["Status Code"] or "N/A"
    )

    c2.metric(
        "Response Time",
        f"{latest['Response Time (ms)']} ms"
    )

    c3.metric(
        "Response Size",
        f"{latest['Response Size (Bytes)']} bytes"
    )

    if latest["Error"]:
        st.warning(latest["Error"])

else:
    st.info("Configure an endpoint and click Test API.")


st.divider()


# History
st.header("API Reliability Overview")

history = st.session_state.api_history

if not history:

    st.info("Test an endpoint to generate reliability analytics.")
    st.stop()


df = pd.DataFrame(history)

total = len(df)

successful = int(df["Success"].sum())

failed = total - successful

success_rate = round(
    successful / total * 100,
    2
)

average_response = round(
    df["Response Time (ms)"].mean(),
    2
)


c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Tests", total)
c2.metric("Successful", successful)
c3.metric("Failed", failed)
c4.metric("Success Rate", f"{success_rate}%")


st.metric(
    "Average Response Time",
    f"{average_response} ms"
)


st.divider()


# Endpoint performance
st.header("Endpoint Performance")

endpoint_summary = (
    df.groupby("URL")
    .agg(
        Total_Tests=("URL", "count"),
        Successful_Tests=("Success", "sum"),
        Average_Response_ms=("Response Time (ms)", "mean")
    )
    .reset_index()
)

endpoint_summary["Success_Rate_%"] = (
    endpoint_summary["Successful_Tests"]
    / endpoint_summary["Total_Tests"]
    * 100
).round(2)

endpoint_summary["Average_Response_ms"] = (
    endpoint_summary["Average_Response_ms"].round(2)
)

st.dataframe(
    endpoint_summary,
    use_container_width=True,
    hide_index=True
)


# Response time chart
st.header("Response Time Analysis")

fig = px.bar(
    df.reset_index(),
    x="index",
    y="Response Time (ms)",
    color="Result",
    title="Response Time per Test",
    labels={"index": "Test Number"}
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Status distribution
st.header("HTTP Test Results")

status_df = (
    df["Result"]
    .value_counts()
    .reset_index()
)

status_df.columns = ["Result", "Count"]

fig = px.pie(
    status_df,
    names="Result",
    values="Count",
    hole=0.45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# History table
st.header("Complete Test History")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# Export
st.header("Export Report")

st.download_button(
    "Download API Test Report",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="api_reliability_report.csv",
    mime="text/csv"
)


if st.button("Clear Test History"):

    st.session_state.api_history = []

    if "latest_result" in st.session_state:
        del st.session_state.latest_result

    st.rerun()