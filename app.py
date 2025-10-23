# --------------------------------------------------------------------------------
# Forensic Case Management System (Complete Single-File App)
#
# HOW TO RUN:
# 1. Save this entire file as 'fms_app.py'
# 2. Make sure you have run the 'db_setup.sql' in MySQL Workbench.
# 3. Update YOUR_PASSWORD in the init_db_connection() function below.
# 4. Open your terminal and run:
#    streamlit run fms_app.py
# --------------------------------------------------------------------------------

import streamlit as st
import pandas as pd
import mysql.connector
from datetime import date

# --- Page Configuration ---
# This sets the dark theme, wide layout, and page title.
st.set_page_config(
    page_title="Forensic Case Management",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Database Connection ---
@st.cache_resource(ttl=3600)
def init_db_connection():
    """Initializes and returns a database connection."""
    try:
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            # !!! IMPORTANT: Update with your MySQL password !!!
            password="Password",  # <-- UPDATE YOUR PASSWORD HERE
            database="fms"
        )
        return con
    except mysql.connector.Error as err:
        st.error(f"Error connecting to database: {err}")
        st.stop() # Stop the app if connection fails

# --- Database Models Class (All-in-One) ---
# This class contains all the functions to interact with your tables.
# --- Database Models Class (All-in-One) ---
# This class contains all the functions to interact with your tables.
class Database:
    def __init__(self, connection):
        if connection is None:
            raise ValueError("Database connection is not provided.")
        self.con = connection
        # Pass 'self' (the Database instance) to the nested classes
        self.case = self._Case(self)
        self.evidence = self._Evidence(self)
        self.suspect = self._Suspect(self)
        self.witness = self._Witness(self)
        self.analysis = self._EvidenceAnalysis(self)
    
    def _execute_query(self, query, params=None, commit=False, fetch_one=False, fetch_all=False):
        """Helper function to execute queries."""
        try:
            res = self.con.cursor()
            res.execute(query, params)
            if commit:
                self.con.commit()
                return res.rowcount
            if fetch_one:
                return res.fetchone()
            if fetch_all:
                return res.fetchall()
            return res # For cursor operations
        except mysql.connector.Error as err:
            st.error(f"Database Error: {err}")
            self.con.rollback() # Rollback changes on error
            return None

    class _Case:
        def __init__(self, db_instance):
            self.db = db_instance # Store the main Database instance

        def add(self, CaseID, CaseName, LeadInvestigator, Status, DateOpened, DateClosed):
            sql = "INSERT INTO cas_e (CaseID,CaseName,LeadInvestigator,Status,DateOpened,DateClosed) VALUES (%s,%s,%s,%s,%s,%s)"
            params = (CaseID, CaseName, LeadInvestigator, Status, DateOpened, DateClosed)
            return self.db._execute_query(sql, params, commit=True)

        def update(self, CaseID, CaseName, LeadInvestigator, Status, DateOpened, DateClosed):
            sql = "UPDATE cas_e SET CaseName=%s,LeadInvestigator=%s,Status=%s,DateOpened=%s,DateClosed=%s WHERE CaseID=%s"
            params = (CaseName, LeadInvestigator, Status, DateOpened, DateClosed, CaseID)
            return self.db._execute_query(sql, params, commit=True)

        def delete(self, CaseID):
            sql = "DELETE FROM cas_e WHERE CaseID = %s"
            return self.db._execute_query(sql, (CaseID,), commit=True)

        def fetch_all(self):
            return self.db._execute_query("SELECT * FROM cas_e", fetch_all=True)

        def fetch_one(self, CaseID):
            result = self.db._execute_query("SELECT * FROM cas_e WHERE CaseID = %s", (CaseID,), fetch_one=True)
            return [result] if result else []

    class _Evidence:
        def __init__(self, db_instance):
            self.db = db_instance # Store the main Database instance

        def add(self, EvidenceID, CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description):
            sql = "INSERT INTO Evidence (EvidenceID,CaseID,DateCollected,CollectedBy,StorageLocation,Location,EvidenceType,Description) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"
            params = (EvidenceID, CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description)
            return self.db._execute_query(sql, params, commit=True)

        def update(self, EvidenceID, CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description):
            sql = "UPDATE Evidence SET CaseID=%s,DateCollected=%s,CollectedBy=%s,StorageLocation=%s,Location=%s,EvidenceType=%s,Description=%s WHERE EvidenceID=%s"
            params = (CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description, EvidenceID)
            return self.db._execute_query(sql, params, commit=True)

        def delete(self, EvidenceID):
            sql = "DELETE FROM Evidence WHERE EvidenceID = %s"
            return self.db._execute_query(sql, (EvidenceID,), commit=True)

        def fetch_all(self):
            return self.db._execute_query("SELECT * FROM Evidence", fetch_all=True)

        def fetch_by_case_id(self, CaseID):
            return self.db._execute_query("SELECT * FROM Evidence WHERE CaseID = %s", (CaseID,), fetch_all=True)

    class _Suspect:
        def __init__(self, db_instance):
            self.db = db_instance # Store the main Database instance
        
        def add(self, SuspectID, CaseID, SuspectName, Age, Gender, Address):
            sql = "INSERT INTO Suspect (SuspectID, CaseID, SuspectName, Age, Gender, Address) VALUES (%s, %s, %s, %s, %s, %s)"
            params = (SuspectID, CaseID, SuspectName, Age, Gender, Address)
            return self.db._execute_query(sql, params, commit=True)

        def update(self, SuspectID, CaseID, SuspectName, Age, Gender, Address):
            sql = "UPDATE Suspect SET CaseID=%s, SuspectName=%s, Age=%s, Gender=%s, Address=%s WHERE SuspectID=%s"
            params = (CaseID, SuspectName, Age, Gender, Address, SuspectID)
            return self.db._execute_query(sql, params, commit=True)

        def delete(self, SuspectID):
            sql = "DELETE FROM Suspect WHERE SuspectID = %s"
            return self.db._execute_query(sql, (SuspectID,), commit=True)

        def fetch_all(self):
            return self.db._execute_query("SELECT * FROM Suspect", fetch_all=True)

        def fetch_by_case_id(self, CaseID):
            return self.db._execute_query("SELECT * FROM Suspect WHERE CaseID = %s", (CaseID,), fetch_all=True)

    class _Witness:
        def __init__(self, db_instance):
            self.db = db_instance # Store the main Database instance
        
        def add(self, WitnessID, CaseID, WitnessName, ContactInfo, Statement):
            sql = "INSERT INTO Witness (WitnessID, CaseID, WitnessName, ContactInfo, Statement) VALUES (%s, %s, %s, %s, %s)"
            params = (WitnessID, CaseID, WitnessName, ContactInfo, Statement)
            return self.db._execute_query(sql, params, commit=True)

        def update(self, WitnessID, CaseID, WitnessName, ContactInfo, Statement):
            sql = "UPDATE Witness SET CaseID=%s, WitnessName=%s, ContactInfo=%s, Statement=%s WHERE WitnessID=%s"
            params = (CaseID, WitnessName, ContactInfo, Statement, WitnessID)
            return self.db._execute_query(sql, params, commit=True)

        def delete(self, WitnessID):
            sql = "DELETE FROM Witness WHERE WitnessID = %s"
            return self.db._execute_query(sql, (WitnessID,), commit=True)
            
        def fetch_all(self):
            return self.db._execute_query("SELECT * FROM Witness", fetch_all=True)

        def fetch_by_case_id(self, CaseID):
            return self.db._execute_query("SELECT * FROM Witness WHERE CaseID = %s", (CaseID,), fetch_all=True)

    class _EvidenceAnalysis:
        def __init__(self, db_instance):
            self.db = db_instance # Store the main Database instance

        def add(self, AnalysisID, EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result):
            sql = "INSERT INTO EvidenceAnalysis (AnalysisID,EvidenceID,AnalysisDetails,AnalyzedBy,DateAnalyzed,Result) VALUES (%s,%s,%s,%s,%s,%s)"
            params = (AnalysisID, EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result)
            return self.db._execute_query(sql, params, commit=True)

        def update(self, AnalysisID, EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result):
            sql = "UPDATE EvidenceAnalysis SET EvidenceID=%s,AnalysisDetails=%s,AnalyzedBy=%s,DateAnalyzed=%s,Result=%s WHERE AnalysisID=%s"
            params = (EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result, AnalysisID)
            return self.db._execute_query(sql, params, commit=True)

        def delete(self, AnalysisID):
            sql = "DELETE FROM EvidenceAnalysis WHERE AnalysisID = %s"
            return self.db._execute_query(sql, (AnalysisID,), commit=True)

        def fetch_all(self):
            return self.db._execute_query("SELECT * FROM EvidenceAnalysis", fetch_all=True)

        def fetch_by_case_id(self, CaseID):
            sql = """
                SELECT a.* FROM EvidenceAnalysis a
                JOIN Evidence e ON a.EvidenceID = e.EvidenceID
                WHERE e.CaseID = %s
            """
            return self.db._execute_query(sql, (CaseID,), fetch_all=True)           
# --- Initialize Connection ---
con = init_db_connection()
db = Database(con)

# --- Helper Function for Displaying Data ---
def show_data(fetch_function, columns, error_message="No data found."):
    """Fetches data, converts to DataFrame, and displays it."""
    data = fetch_function()
    if data:
        df = pd.DataFrame(data, columns=columns)
        st.dataframe(df, use_container_width=True)
    else:
        st.info(error_message)


# --- Sidebar Navigation ---
st.sidebar.title("Navigation")
app_mode = st.sidebar.radio(
    "Choose your view:",
    ("Full Management (CRUD)", "Case-wise Search"),
    key="app_mode"
)


# ==============================================================================
# --- VIEW 1: Full Management (CRUD) ---
# ==============================================================================
if app_mode == "Full Management (CRUD)":
    st.title("⚖️ Forensic Case Management System")
    st.text("Manage all records in the database.")

    tab_case, tab_evidence, tab_suspect, tab_witness, tab_analysis = st.tabs(
        ["Cases", "Evidence", "Suspects", "Witnesses", "Evidence Analysis"]
    )

    # --- Cases Tab ---
    with tab_case:
        st.header("Manage Cases")
        with st.expander("Add, Update, or Delete a Case"):
            with st.form("case_form", clear_on_submit=True):
                action = st.radio("Select Action", ["Add", "Update", "Delete"], horizontal=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    case_id = st.text_input("Case ID (Required for Update/Delete)")
                    case_name = st.text_input("Case Name")
                    lead_inv = st.text_input("Lead Investigator")
                with col2:
                    status = st.selectbox("Status", ["Open", "Closed", "Archived"])
                    date_opened = st.date_input("Date Opened")
                    date_closed = st.date_input("Date Closed", value=None)

                submitted = st.form_submit_button("Submit")

                if submitted:
                    date_closed_val = date_closed if date_closed else None
                    if action == "Add":
                        if not all([case_id, case_name, lead_inv, status, date_opened]):
                            st.warning("Please fill all fields to add a case.")
                        else:
                            db.case.add(case_id, case_name, lead_inv, status, date_opened, date_closed_val)
                            st.success(f"Successfully added Case {case_id}")
                    
                    elif action == "Update":
                        if not case_id:
                            st.warning("Case ID is required for updating.")
                        else:
                            db.case.update(case_id, case_name, lead_inv, status, date_opened, date_closed_val)
                            st.success(f"Successfully updated Case {case_id}")
                    
                    elif action == "Delete":
                        if not case_id:
                            st.warning("Case ID is required for deleting.")
                        else:
                            db.case.delete(case_id)
                            st.success(f"Successfully deleted Case {case_id}")

        st.subheader("All Cases")
        case_cols = ["CaseID", "CaseName", "LeadInvestigator", "Status", "DateOpened", "DateClosed"]
        show_data(db.case.fetch_all, case_cols, "No cases found.")

    # --- Evidence Tab ---
    with tab_evidence:
        st.header("Manage Evidence")
        with st.expander("Add, Update, or Delete Evidence"):
            with st.form("evidence_form", clear_on_submit=True):
                action = st.radio("Select Action", ["Add", "Update", "Delete"], horizontal=True, key="evidence_action")
                
                col1, col2 = st.columns(2)
                with col1:
                    evidence_id = st.text_input("Evidence ID (Required for Update/Delete)")
                    case_id = st.text_input("Case ID (Must exist in Cases)")
                    collected_by = st.text_input("Collected By")
                    date_collected = st.date_input("Date Collected")
                with col2:
                    storage_location = st.text_input("Storage Location")
                    location = st.text_input("Location Found")
                    evidence_type = st.text_input("Evidence Type")
                
                description = st.text_area("Description")
                
                submitted = st.form_submit_button("Submit")
                
                if submitted:
                    if action == "Add":
                        db.evidence.add(evidence_id, case_id, date_collected, collected_by, storage_location, location, evidence_type, description)
                        st.success(f"Successfully added Evidence {evidence_id}")
                    elif action == "Update":
                        if not evidence_id: st.warning("Evidence ID is required.")
                        else:
                            db.evidence.update(evidence_id, case_id, date_collected, collected_by, storage_location, location, evidence_type, description)
                            st.success(f"Successfully updated Evidence {evidence_id}")
                    elif action == "Delete":
                        if not evidence_id: st.warning("Evidence ID is required.")
                        else:
                            db.evidence.delete(evidence_id)
                            st.success(f"Successfully deleted Evidence {evidence_id}")
        
        st.subheader("All Evidence")
        evidence_cols = ["EvidenceID", "CaseID", "DateCollected", "CollectedBy", "StorageLocation", "Location", "EvidenceType", "Description"]
        show_data(db.evidence.fetch_all, evidence_cols, "No evidence found.")

    # --- Suspects Tab ---
    with tab_suspect:
        st.header("Manage Suspects")
        with st.expander("Add, Update, or Delete a Suspect"):
            with st.form("suspect_form", clear_on_submit=True):
                action = st.radio("Select Action", ["Add", "Update", "Delete"], horizontal=True, key="suspect_action")
                
                col1, col2 = st.columns(2)
                with col1:
                    suspect_id = st.text_input("Suspect ID (Required for Update/Delete)")
                    case_id = st.text_input("Case ID (Must exist in Cases)")
                    suspect_name = st.text_input("Suspect Name")
                with col2:
                    age = st.number_input("Age", min_value=0, max_value=120, step=1)
                    gender = st.selectbox("Gender", ["Male", "Female", "Other", "Unknown"])
                
                address = st.text_area("Address")
                
                submitted = st.form_submit_button("Submit")
                
                if submitted:
                    if action == "Add":
                        db.suspect.add(suspect_id, case_id, suspect_name, age, gender, address)
                        st.success(f"Successfully added Suspect {suspect_id}")
                    elif action == "Update":
                        if not suspect_id: st.warning("Suspect ID is required.")
                        else:
                            db.suspect.update(suspect_id, case_id, suspect_name, age, gender, address)
                            st.success(f"Successfully updated Suspect {suspect_id}")
                    elif action == "Delete":
                        if not suspect_id: st.warning("Suspect ID is required.")
                        else:
                            db.suspect.delete(suspect_id)
                            st.success(f"Successfully deleted Suspect {suspect_id}")

        st.subheader("All Suspects")
        suspect_cols = ["SuspectID", "CaseID", "SuspectName", "Age", "Gender", "Address"]
        show_data(db.suspect.fetch_all, suspect_cols, "No suspects found.")

    # --- Witnesses Tab ---
    with tab_witness:
        st.header("Manage Witnesses")
        with st.expander("Add, Update, or Delete a Witness"):
            with st.form("witness_form", clear_on_submit=True):
                action = st.radio("Select Action", ["Add", "Update", "Delete"], horizontal=True, key="witness_action")
                
                col1, col2 = st.columns(2)
                with col1:
                    witness_id = st.text_input("Witness ID (Required for Update/Delete)")
                    case_id = st.text_input("Case ID (Must exist in Cases)")
                with col2:
                    witness_name = st.text_input("Witness Name")
                    contact_info = st.text_input("Contact Info")
                
                statement = st.text_area("Statement")
                
                submitted = st.form_submit_button("Submit")
                
                if submitted:
                    if action == "Add":
                        db.witness.add(witness_id, case_id, witness_name, contact_info, statement)
                        st.success(f"Successfully added Witness {witness_id}")
                    elif action == "Update":
                        if not witness_id: st.warning("Witness ID is required.")
                        else:
                            db.witness.update(witness_id, case_id, witness_name, contact_info, statement)
                            st.success(f"Successfully updated Witness {witness_id}")
                    elif action == "Delete":
                        if not witness_id: st.warning("Witness ID is required.")
                        else:
                            db.witness.delete(witness_id)
                            st.success(f"Successfully deleted Witness {witness_id}")
        
        st.subheader("All Witnesses")
        witness_cols = ["WitnessID", "CaseID", "WitnessName", "ContactInfo", "Statement"]
        show_data(db.witness.fetch_all, witness_cols, "No witnesses found.")

    # --- Evidence Analysis Tab ---
    with tab_analysis:
        st.header("Manage Evidence Analysis")
        with st.expander("Add, Update, or Delete an Analysis Record"):
            with st.form("analysis_form", clear_on_submit=True):
                action = st.radio("Select Action", ["Add", "Update", "Delete"], horizontal=True, key="analysis_action")
                
                col1, col2 = st.columns(2)
                with col1:
                    analysis_id = st.text_input("Analysis ID (Required for Update/Delete)")
                    evidence_id = st.text_input("Evidence ID (Must exist in Evidence)")
                with col2:
                    analyzed_by = st.text_input("Analyzed By")
                    date_analyzed = st.date_input("Date Analyzed")
                
                analysis_details = st.text_area("Analysis Details")
                result = st.text_area("Result")
                
                submitted = st.form_submit_button("Submit")
                
                if submitted:
                    if action == "Add":
                        db.analysis.add(analysis_id, evidence_id, analysis_details, analyzed_by, date_analyzed, result)
                        st.success(f"Successfully added Analysis {analysis_id}")
                    elif action == "Update":
                        if not analysis_id: st.warning("Analysis ID is required.")
                        else:
                            db.analysis.update(analysis_id, evidence_id, analysis_details, analyzed_by, date_analyzed, result)
                            st.success(f"Successfully updated Analysis {analysis_id}")
                    elif action == "Delete":
                        if not analysis_id: st.warning("Analysis ID is required.")
                        else:
                            db.analysis.delete(analysis_id)
                            st.success(f"Successfully deleted Analysis {analysis_id}")
        
        st.subheader("All Evidence Analysis")
        analysis_cols = ["AnalysisID", "EvidenceID", "AnalysisDetails", "AnalyzedBy", "DateAnalyzed", "Result"]
        show_data(db.analysis.fetch_all, analysis_cols, "No analysis records found.")


# ==============================================================================
# --- VIEW 2: Case-wise Search ---
# ==============================================================================
elif app_mode == "Case-wise Search":
    st.title("🔎 Case-wise Search")
    st.text("Enter a Case ID to see all related information.")

    case_id_input = st.text_input("Enter Case ID to search:")

    if st.button("Search") or case_id_input:
        if case_id_input:
            # --- Show Case Details ---
            st.header(f"Case Details: {case_id_input}")
            case_cols = ["CaseID", "CaseName", "LeadInvestigator", "Status", "DateOpened", "DateClosed"]
            show_data(lambda: db.case.fetch_one(case_id_input), case_cols, "No case details found for this ID.")

            # --- Show Related Evidence ---
            st.header("Related Evidence")
            evidence_cols = ["EvidenceID", "CaseID", "DateCollected", "CollectedBy", "StorageLocation", "Location", "EvidenceType", "Description"]
            show_data(lambda: db.evidence.fetch_by_case_id(case_id_input), evidence_cols, "No evidence found for this case.")

            # --- Show Related Suspects ---
            st.header("Related Suspects")
            suspect_cols = ["SuspectID", "CaseID", "SuspectName", "Age", "Gender", "Address"]
            show_data(lambda: db.suspect.fetch_by_case_id(case_id_input), suspect_cols, "No suspects found for this case.")
            
            # --- Show Related Witnesses ---
            st.header("Related Witnesses")
            witness_cols = ["WitnessID", "CaseID", "WitnessName", "ContactInfo", "Statement"]
            show_data(lambda: db.witness.fetch_by_case_id(case_id_input), witness_cols, "No witnesses found for this case.")

            # --- Show Related Analysis (via Evidence) ---
            st.header("Related Evidence Analysis")
            analysis_cols = ["AnalysisID", "EvidenceID", "AnalysisDetails", "AnalyzedBy", "DateAnalyzed", "Result"]
            show_data(lambda: db.analysis.fetch_by_case_id(case_id_input), analysis_cols, "No evidence analysis found for this case.")
            
        else:
            st.warning("Please enter a Case ID.")