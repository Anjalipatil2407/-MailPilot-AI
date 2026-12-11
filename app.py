
import streamlit as st
import requests
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MailPilot AI",
    page_icon="✉️",
    layout="centered"
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #FAF5F8;
}

h1, h2, h3 {
    color: #6D2C5F !important;
}

p, label, .stMarkdown {
    color: #3F3040;
}

[data-testid="stSidebar"] {
    background-color: #F8D7E3;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background-color: white;
    color: #352536;
    border: 1px solid #D9B3C9;
    border-radius: 9px;
}

.stButton > button {
    background-color: #6D2C5F;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #874276;
    color: white;
}

.result-card {
    background-color: white;
    border: 1px solid #E8CEDD;
    border-left: 5px solid #C57AA9;
    border-radius: 10px;
    padding: 17px;
    margin: 12px 0;
    box-shadow: 0 2px 8px rgba(109, 44, 95, 0.06);
}

.result-label {
    color: #8A547A;
    font-size: 13px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.result-value {
    color: #352536;
    font-size: 15px;
    line-height: 1.6;
    overflow-wrap: anywhere;
}

.footer {
    text-align: center;
    color: #987B91;
    font-size: 12px;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PRIVATE N8N WEBHOOK CONFIGURATION
# --------------------------------------------------

try:
    webhook_url = st.secrets["N8N_WEBHOOK_URL"]
except Exception:
    webhook_url = ""


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    "<h1 style='text-align:center;'>✉️ MailPilot AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#987B91;'>"
    "AI-Powered Email Classification and Response Automation"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

st.write(
    "Enter an email below to analyse its category, priority, "
    "required action, summary, and reasoning using MailPilot AI."
)


# --------------------------------------------------
# EMAIL INPUT FORM
# --------------------------------------------------

with st.form("email_analysis_form"):

    st.subheader("📩 Email Details")

    sender = st.text_input(
        "Sender Email",
        placeholder="example@email.com"
    )

    subject = st.text_input(
        "Email Subject",
        placeholder="Enter the email subject"
    )

    body = st.text_area(
        "Email Body",
        placeholder="Paste the email content here...",
        height=180
    )

    submitted = st.form_submit_button(
        "Analyse Email",
        use_container_width=True
    )


# --------------------------------------------------
# EMAIL ANALYSIS
# --------------------------------------------------

if submitted:

    if not sender.strip() or not subject.strip() or not body.strip():
        st.warning("Please fill in all email details.")

    elif not webhook_url:
        st.error(
            "The n8n webhook is not configured. "
            "Please configure N8N_WEBHOOK_URL in Streamlit secrets."
        )

    else:

        payload = {
            "sender": sender.strip(),
            "subject": subject.strip(),
            "body": body.strip()
        }

        try:
            with st.spinner("MailPilot AI is analysing your email..."):

                response = requests.post(
                    webhook_url,
                    json=payload,
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()

            # Handle both direct JSON and nested output formats
            if isinstance(result, dict) and isinstance(
                result.get("output"), dict
            ):
                result = result["output"]

            if not isinstance(result, dict):
                st.error("Unexpected response received from n8n.")
                st.stop()

            st.success("Email submitted successfully!")

            st.subheader("📊 Email Analysis Results")

            # Display all five AI-generated fields
            fields = [
                ("Category", "category"),
                ("Priority", "priority"),
                ("Required Action", "required_action"),
                ("Summary", "summary"),
                ("Reasoning", "reasoning")
            ]

            for label, key in fields:

                value = result.get(key, "Not provided")

                safe_label = html.escape(label)
                safe_value = html.escape(str(value))

                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">{safe_label}</div>
                        <div class="result-value">{safe_value}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        except requests.exceptions.Timeout:
            st.error(
                "The request timed out. Please check your n8n execution "
                "and try again."
            )

        except requests.exceptions.RequestException as error:
            st.error(f"Connection error: {error}")

        except ValueError:
            st.error(
                "The response from n8n was not valid JSON."
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    MailPilot AI | Powered by Python, Streamlit and n8n
</div>
""", unsafe_allow_html=True)
