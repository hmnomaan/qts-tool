import streamlit as st
import pandas as pd
import json

# Placeholder data for the PoC, as specified in the briefing document.
# In a full implementation, this data would come from vector stores and a live database.
REGULATIONS_DATA = [
    {"reg_id": "GDPR-32", "source": "GDPR", "type": "article", "title": "Security of processing", "text": "The controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk..."},
    {"reg_id": "ISO-A.12", "source": "ISO27001", "type": "control", "title": "Operations security", "text": "Management of technical vulnerabilities. Information about technical vulnerabilities of information systems being used shall be obtained in a timely fashion..."},
]

CONTROLS_DATA = [
    {"control_id": "C-AC-01", "domain": "Access Control", "title": "Account provisioning", "description": "SOP-AC-01 for user account creation and management."},
    {"control_id": "C-IS-05", "domain": "Information Security", "title": "Secure configuration", "description": "Standard operating procedure for secure configuration of servers."},
]

EVIDENCE_DATA = [
    {"evidence_id": "E-001", "control_id": "C-AC-01", "type": "doc", "location": "files/sop_ac_01.pdf", "description": "SOP document for account provisioning."},
    {"evidence_id": "E-002", "control_id": "C-IS-05", "type": "log", "location": "files/server_config_log.csv", "description": "Log file for server configuration changes."},
]

# Simple mapping logic to simulate the LangChain agent's output.
# This would be a more complex process involving LLM and RAG in a real-world scenario.
MOCK_MAPPINGS = {
    "GDPR-32": {
        "controls": [
            {"control_id": "C-AC-01", "score": 1, "citations": ["E-001"]},
            {"control_id": "C-IS-05", "score": 0.5, "citations": ["E-002"]},
        ],
    },
}

# Functions to simulate data retrieval
def get_regulation_by_id(reg_id):
    """Retrieves a regulation by its ID from the mock data."""
    for reg in REGULATIONS_DATA:
        if reg['reg_id'] == reg_id:
            return reg
    return None

def get_control_by_id(control_id):
    """Retrieves a control by its ID from the mock data."""
    for ctrl in CONTROLS_DATA:
        if ctrl['control_id'] == control_id:
            return ctrl
    return None

def get_evidence_by_id(evidence_id):
    """Retrieves evidence by its ID from the mock data."""
    for evd in EVIDENCE_DATA:
        if evd['evidence_id'] == evidence_id:
            return evd
    return None

# Streamlit UI
st.set_page_config(layout="wide")

st.title("Quantineers Compliance Evidence Assistant (PoC)")
st.subheader("Automating the mapping of regulations to controls and evidence")

# Sidebar for controls and filters (as per the Polish step in the briefing)
st.sidebar.header("PoC Controls")
selected_regulation_id = st.sidebar.selectbox(
    "Select a Regulation to Analyze",
    ["Select...", "GDPR-32", "ISO-A.12"]
)

# Main content area
if selected_regulation_id == "Select...":
    st.info("Please select a regulation from the sidebar to begin the analysis.")
else:
    st.header("Coverage Matrix")
    
    # Simulate fetching data for the selected regulation
    selected_regulation = get_regulation_by_id(selected_regulation_id)
    if selected_regulation:
        st.markdown(f"**Regulation:** `{selected_regulation['reg_id']}` - *{selected_regulation['title']}*")
        st.write(selected_regulation['text'])
        
        # Display the coverage matrix table
        if selected_regulation_id in MOCK_MAPPINGS:
            mappings = MOCK_MAPPINGS[selected_regulation_id]["controls"]
            
            # Prepare data for the DataFrame
            coverage_data = []
            for mapping in mappings:
                control = get_control_by_id(mapping['control_id'])
                if control:
                    evidence_list = ", ".join(mapping['citations'])
                    coverage_data.append({
                        "Control ID": control['control_id'],
                        "Domain": control['domain'],
                        "Title": control['title'],
                        "Score": f"{mapping['score'] * 100}%",
                        "Evidence Citations": evidence_list
                    })

            st.dataframe(pd.DataFrame(coverage_data), use_container_width=True)
            
            # Simulate the "detail drawer" view
            st.markdown("---")
            st.subheader("Detail View with Citations")
            for mapping in mappings:
                with st.expander(f"Details for Control: {mapping['control_id']}"):
                    control = get_control_by_id(mapping['control_id'])
                    st.write(f"**Control:** `{control['control_id']}` - *{control['title']}*")
                    st.write(f"**Description:** {control['description']}")
                    st.write("**Mapped Evidence:**")
                    
                    for evidence_id in mapping['citations']:
                        evidence = get_evidence_by_id(evidence_id)
                        if evidence:
                            st.write(f"- `{evidence['evidence_id']}`: *{evidence['description']}*")
                            st.write(f"  - **Type:** {evidence['type']}")
                            st.write(f"  - **Location:** {evidence['location']}")
        else:
            st.warning("No mappings found for the selected regulation.")
            
        # Simulate Export to DOCX/PDF
        st.markdown("---")
        st.subheader("Export Audit Brief")
        st.write("This button simulates the export of a detailed audit brief.")
        if st.button("Export to DOCX"):
            st.success("A document with the audit brief has been generated! (Simulated)")
            st.markdown("This would be a file download in a production environment.")

        # Simulate Audit Log
        st.markdown("---")
        st.subheader("Audit Log")
        st.write("This section shows the traceability of the mapping process.")
        mock_log = {
            "prompt": "Map GDPR-32 to relevant controls and evidence.",
            "retrieved_documents": [
                {"id": "GDPR-32", "text": "..."},
                {"id": "C-AC-01", "text": "..."},
                {"id": "E-001", "text": "..."},
            ],
            "scores": [
                {"control_id": "C-AC-01", "score": 1},
                {"control_id": "C-IS-05", "score": 0.5},
            ]
        }
        st.json(mock_log)
