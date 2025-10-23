# import mysql.connector

# class Database:
#     """
#     Consolidated class to manage all database operations.
#     It holds nested classes for each table.
#     """
#     def __init__(self, connection):
#         if connection is None:
#             raise ValueError("Database connection is not provided.")
#         self.con = connection
#         # Instantiate all model managers
#         self.case = self._Case(self.con)
#         self.evidence = self._Evidence(self.con)
#         self.suspect = self._Suspect(self.con)
#         self.witness = self._Witness(self.con)
#         self.analysis = self._EvidenceAnalysis(self.con)

#     class _Case:
#         def __init__(self, con):
#             self.con = con

#         def add(self, CaseID, CaseName, LeadInvestigator, Status, DateOpened, DateClosed):
#             res = self.con.cursor()
#             sql = "insert into cas_e (CaseID,CaseName,LeadInvestigator,Status,DateOpened,DateClosed) values (%s,%s,%s,%s,%s,%s)"
#             user = (CaseID, CaseName, LeadInvestigator, Status, DateOpened, DateClosed or None)
#             res.execute(sql, user)
#             self.con.commit()

#         def update(self, CaseID, CaseName, LeadInvestigator, Status, DateOpened, DateClosed):
#             res = self.con.cursor()
#             sql = "update cas_e set CaseName=%s,LeadInvestigator=%s,Status=%s,DateOpened=%s,DateClosed=%s where CaseID=%s"
#             user = (CaseName, LeadInvestigator, Status, DateOpened, DateClosed or None, CaseID)
#             res.execute(sql, user)
#             self.con.commit()

#         def delete(self, CaseID):
#             res = self.con.cursor()
#             sql = "delete from cas_e where CaseID = %s"
#             res.execute(sql, (CaseID,))
#             self.con.commit()

#         def fetch_all(self):
#             res = self.con.cursor()
#             res.execute("select * from cas_e")
#             return res.fetchall()

#         def fetch_one(self, CaseID):
#             res = self.con.cursor()
#             res.execute("SELECT * FROM cas_e WHERE CaseID = %s", (CaseID,))
#             # fetchone() returns a single tuple, we wrap it in a list for consistency
#             result = res.fetchone()
#             return [result] if result else []

#     class _Evidence:
#         def __init__(self, con):
#             self.con = con

#         def add(self, EvidenceID, CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description):
#             res = self.con.cursor()
#             sql = "insert into Evidence (EvidenceID,CaseID,DateCollected,CollectedBy,StorageLocation,Location,EvidenceType,Description) values (%s,%s,%s,%s,%s,%s,%s,%s)"
#             user = (EvidenceID, CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description)
#             res.execute(sql, user)
#             self.con.commit()

#         def update(self, EvidenceID, CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description):
#             res = self.con.cursor()
#             sql = "update Evidence set CaseID=%s,DateCollected=%s,CollectedBy=%s,StorageLocation=%s,Location=%s,EvidenceType=%s,Description=%s where EvidenceID=%s"
#             user = (CaseID, DateCollected, CollectedBy, StorageLocation, Location, EvidenceType, Description, EvidenceID)
#             res.execute(sql, user)
#             self.con.commit()

#         def delete(self, EvidenceID):
#             res = self.con.cursor()
#             sql = "delete from Evidence where EvidenceID = %s"
#             res.execute(sql, (EvidenceID,))
#             self.con.commit()

#         def fetch_all(self):
#             res = self.con.cursor()
#             res.execute("select * from Evidence")
#             return res.fetchall()

#         def fetch_by_case_id(self, CaseID):
#             res = self.con.cursor()
#             res.execute("SELECT * FROM Evidence WHERE CaseID = %s", (CaseID,))
#             return res.fetchall()

#     class _Suspect:
#         def __init__(self, con):
#             self.con = con
        
#         def add(self, SuspectID, CaseID, SuspectName, Age, Gender, Address):
#             res = self.con.cursor()
#             sql = "INSERT INTO Suspect (SuspectID, CaseID, SuspectName, Age, Gender, Address) VALUES (%s, %s, %s, %s, %s, %s)"
#             user = (SuspectID, CaseID, SuspectName, Age, Gender, Address)
#             res.execute(sql, user)
#             self.con.commit()

#         def update(self, SuspectID, CaseID, SuspectName, Age, Gender, Address):
#             res = self.con.cursor()
#             sql = "UPDATE Suspect SET CaseID=%s, SuspectName=%s, Age=%s, Gender=%s, Address=%s WHERE SuspectID=%s"
#             user = (CaseID, SuspectName, Age, Gender, Address, SuspectID)
#             res.execute(sql, user)
#             self.con.commit()

#         def delete(self, SuspectID):
#             res = self.con.cursor()
#             sql = "DELETE FROM Suspect WHERE SuspectID = %s"
#             res.execute(sql, (SuspectID,))
#             self.con.commit()

#         def fetch_all(self):
#             res = self.con.cursor()
#             res.execute("SELECT * FROM Suspect")
#             return res.fetchall()

#         def fetch_by_case_id(self, CaseID):
#             res = self.con.cursor()
#             res.execute("SELECT * FROM Suspect WHERE CaseID = %s", (CaseID,))
#             return res.fetchall()

#     class _Witness:
#         def __init__(self, con):
#             self.con = con
        
#         def add(self, WitnessID, CaseID, WitnessName, ContactInfo, Statement):
#             res = self.con.cursor()
#             sql = "INSERT INTO Witness (WitnessID, CaseID, WitnessName, ContactInfo, Statement) VALUES (%s, %s, %s, %s, %s)"
#             params = (WitnessID, CaseID, WitnessName, ContactInfo, Statement)
#             res.execute(sql, params)
#             self.con.commit()

#         def update(self, WitnessID, CaseID, WitnessName, ContactInfo, Statement):
#             res = self.con.cursor()
#             sql = "UPDATE Witness SET CaseID=%s, WitnessName=%s, ContactInfo=%s, Statement=%s WHERE WitnessID=%s"
#             params = (CaseID, WitnessName, ContactInfo, Statement, WitnessID)
#             res.execute(sql, params)
#             self.con.commit()

#         def delete(self, WitnessID):
#             res = self.con.cursor()
#             sql = "DELETE FROM Witness WHERE WitnessID = %s"
#             res.execute(sql, (WitnessID,))
#             self.con.commit()

            
#         def fetch_all(self):
#             res = self.con.cursor()
#             res.execute("SELECT * FROM Witness")
#             return res.fetchall()

#         def fetch_by_case_id(self, CaseID):
#             res = self.con.cursor()
#             res.execute("SELECT * FROM Witness WHERE CaseID = %s", (CaseID,))
#             return res.fetchall()

#     class _EvidenceAnalysis:
#         def __init__(self, con):
#             self.con = con

#         def add(self, AnalysisID, EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result):
#             res = self.con.cursor()
#             sql = "insert into EvidenceAnalysis (AnalysisID,EvidenceID,AnalysisDetails,AnalyzedBy,DateAnalyzed,Result) values (%s,%s,%s,%s,%s,%s)"
#             user = (AnalysisID, EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result)
#             res.execute(sql, user)
#             self.con.commit()

#         def update(self, AnalysisID, EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result):
#             res = self.con.cursor()
#             sql = "update EvidenceAnalysis set EvidenceID=%s,AnalysisDetails=%s,AnalyzedBy=%s,DateAnalyzed=%s,Result=%s where AnalysisID=%s"
#             user = (EvidenceID, AnalysisDetails, AnalyzedBy, DateAnalyzed, Result, AnalysisID)
#             res.execute(sql, user)
#             self.con.commit()

#         def delete(self, AnalysisID):
#             res = self.con.cursor()
#             sql = "delete from EvidenceAnalysis where AnalysisID = %s"
#             res.execute(sql, (AnalysisID,))
#             self.con.commit()

#         def fetch_all(self):
#             res = self.con.cursor()
#             res.execute("select * from EvidenceAnalysis")
#             return res.fetchall()

#         def fetch_by_case_id(self, CaseID):
#             """ Fetches analysis records by joining with the Evidence table """
#             res = self.con.cursor()
#             sql = """
#                 SELECT a.* FROM EvidenceAnalysis a
#                 JOIN Evidence e ON a.EvidenceID = e.EvidenceID
#                 WHERE e.CaseID = %s
#             """
#             res.execute(sql, (CaseID,))
#             return res.fetchall()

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