import streamlit as st
import boto3
import uuid

# --- CONFIGURATION ---
AGENT_ID = 'YOUR_AGENT_ID'          # e.g., 'FBIPJUIPKN'
ALIAS_ID = 'YOUR_ALIAS_ID'          # e.g., 'TSTALIASID'
REGION = 'ap-south-1'               # Your AWS Region
LOGO_PATH = 'https://streamlit.io/images/brand/streamlit-mark-color.png' # Replace with your actual logo file path or URL

# --- PAGE SETTINGS (Must be the first Streamlit command) ---
# Adding layout="wide" fixes the issue where the UI is not showing on the full webpage
st.set_page_config(page_title="IoT Log Whisperer", page_icon="🔍", layout="wide")

# --- UI BRANDING ---
# This natively places your logo in the top left corner of the app
st.logo(LOGO_PATH)

# --- CACHED AWS CLIENT ---
# Wrapping the boto3 client in @st.cache_resource fixes the slow loading times!
# It ensures AWS credentials and connection pools are only initialized exactly once.
@st.cache_resource
def get_bedrock_client():
    return boto3.client('bedrock-agent-runtime', region_name=REGION)

bedrock_client = get_bedrock_client()

# --- SESSION STATE ---
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- UI LAYOUT ---
st.title("🔍 IoT Log Whisperer")
st.caption("Your autonomous AWS CloudWatch Logs troubleshooting assistant.")

# Display all previous chat messages on the screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CHAT INTERACTION ---
if prompt := st.chat_input("Ask about IoT logs (e.g., 'Check Device-A123 latency')..."):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        with st.spinner("Analyzing CloudWatch Logs..."):
            try:
                # Invoke the Bedrock Agent using the cached client
                response = bedrock_client.invoke_agent(
                    agentId=AGENT_ID,
                    agentAliasId=ALIAS_ID,
                    sessionId=st.session_state.session_id,
                    inputText=prompt
                )
                
                for event in response.get('completion'):
                    if 'chunk' in event:
                        chunk_data = event['chunk']['bytes'].decode('utf-8')
                        full_response += chunk_data
                        message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})

            except Exception as e:
                st.error(f"Error communicating with Bedrock: {str(e)}")
