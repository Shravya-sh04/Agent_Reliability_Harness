import streamlit as st
import pandas as pd
from database.db import initialize_db, get_all_runs

st.set_page_config(
    page_title="Agent Tool-Call Reliability Dashboard",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Agent Tool-Call Reliability Dashboard")
st.caption("Local evaluation dashboard for AI agent tool-call tests.")

initialize_db()
rows = get_all_runs()

if not rows:
    st.info("No test runs are saved yet. Generate scenarios, then run `python run_tests.py`.")
    st.code("python generate_scenarios.py\npython run_tests.py", language="powershell")
    st.stop()

df = pd.DataFrame(rows)
df["status"] = df["passed"].map({1: "PASS", 0: "FAIL"})
total = len(df)
passed = int(df["passed"].sum())
failed = total - passed
rate = (passed / total * 100) if total else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Saved test runs", total)
c2.metric("Passed", passed)
c3.metric("Failed", failed)
c4.metric("Pass rate", f"{rate:.1f}%")

st.subheader("Results by model")
model_summary = (
    df.groupby("model", dropna=False)
      .agg(total=("id", "count"), passed=("passed", "sum"))
      .reset_index()
)
model_summary["failed"] = model_summary["total"] - model_summary["passed"]
model_summary["pass_rate_%"] = (
    model_summary["passed"] / model_summary["total"] * 100
).round(1)
st.dataframe(model_summary, use_container_width=True, hide_index=True)

st.subheader("Run history")
display_cols = [
    c for c in [
        "id", "created_at", "test_name", "model",
        "expected_tool", "actual_tool", "status"
    ] if c in df.columns
]
st.dataframe(df[display_cols], use_container_width=True, hide_index=True)

st.subheader("Filter results")
statuses = st.multiselect(
    "Status", ["PASS", "FAIL"], default=["PASS", "FAIL"]
)
filtered = df[df["status"].isin(statuses)]
st.dataframe(filtered[display_cols], use_container_width=True, hide_index=True)

failed_rows = df[df["passed"] == 0]
if not failed_rows.empty:
    st.subheader("Failed test details")
    st.dataframe(
        failed_rows[
            [c for c in [
                "test_name", "model", "expected_tool",
                "actual_tool", "expected_arguments", "actual_arguments"
            ] if c in failed_rows.columns]
        ],
        use_container_width=True,
        hide_index=True
    )
