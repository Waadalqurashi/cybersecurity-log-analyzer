import streamlit as st

# Page settings (must be first Streamlit command)
st.set_page_config(
    page_title="Waad's Cybersecurity Log Analyzer",
    page_icon="🔒",
    layout="wide"
)

# TOP BAR (logo + title)
col1, col2 = st.columns([1, 6])

with col1:
    st.image("waad_logo.png", width=80)

with col2:
    st.title("Waad's Cybersecurity Log Analyzer")
    st.caption("Cybersecurity Log Analysis Tool")

# File upload
uploaded_file = st.file_uploader(
    "Upload a log file",
    type=["txt"]
)

if uploaded_file is not None:

    failed_attempts = {}
    total_failed = 0

    lines = uploaded_file.read().decode("utf-8").splitlines()

    for line in lines:

        if "FAILED LOGIN" in line:

            total_failed += 1

            ip = line.split()[-1]

            if ip in failed_attempts:
                failed_attempts[ip] += 1
            else:
                failed_attempts[ip] = 1

    st.subheader("Security Report")

    st.write(f"Total Failed Attempts: {total_failed}")

    for ip, count in failed_attempts.items():

        st.write(f"IP: {ip} | Failed Attempts: {count}")

        if count >= 3:
            st.error(f"Suspicious IP detected: {ip}")