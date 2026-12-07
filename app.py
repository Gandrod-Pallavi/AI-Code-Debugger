import streamlit as st
import debugger
import importlib

importlib.reload(debugger)

run_all_checks = debugger.run_all_checks

st.set_page_config(
    page_title="AI Code Debugger",
    page_icon="🐞",
    layout="wide"
)

st.title("🐞 AI Code Debugger")
st.write("An intelligent Python code debugging assistant.")

st.info("Paste your Python code below to identify and understand errors.")

code = st.text_area(
    "Enter your Python Code:",
    height=300,
    placeholder="Write or paste your Python code here..."
)

if st.button("🔍 Debug Code"):

    if code.strip():

        results = run_all_checks(code)

        st.subheader("Debugging Results")

        for result in results:

            if result["status"] == "Success":
                st.success(result["message"])

            else:
                st.error(f'ERROR DETECTED: {result["type"]}')

                st.write("**LINE NUMBER:**")
                st.write(result.get("line", "Not available"))

                st.write("**REASON:**")
                st.write(result.get("reason", result["message"]))

                st.write("**SUGGESTED SOLUTION:**")
                st.write(result.get("solution", "Check the code for errors."))

                if result.get("corrected_code"):
                    st.write("**CORRECTED CODE:**")
                    st.code(result["corrected_code"], language="python")

    else:
        st.warning("Please enter Python code.")