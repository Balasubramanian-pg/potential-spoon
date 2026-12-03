import os
import duckdb
import pandas as pd

DEFAULT_DB_PATH = os.getenv('DUCKDB_PATH', 'include/data/healthcare_analytics.duckdb')

def get_duckdb_connection(db_path=None):
    if db_path is None:
        db_path = DEFAULT_DB_PATH
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    return duckdb.connect(db_path)

def initialize_schema(conn=None):
    close_after = False
    if conn is None:
        conn = get_duckdb_connection()
        close_after = True
    
    conn.execute('''
    CREATE TABLE IF NOT EXISTS stg_hospice_demographics (
        hospice_type VARCHAR,
        demographics VARCHAR,
        subgroup VARCHAR,
        year INTEGER,
        count INTEGER
    );
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS stg_public_health_surveillance (
        date VARCHAR,
        cases BIGINT,
        deaths BIGINT,
        source VARCHAR,
        fetched_at VARCHAR
    );
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS stg_fda_adverse_events (
        safety_report_id VARCHAR,
        receive_date VARCHAR,
        serious INTEGER,
        seriousness_death INTEGER,
        seriousness_hospitalization INTEGER,
        seriousness_life_threatening INTEGER,
        patient_sex VARCHAR,
        patient_age DOUBLE,
        primary_reaction VARCHAR,
        reaction_count INTEGER,
        primary_drug VARCHAR
    );
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS stg_fda_recalls (
        recall_number VARCHAR,
        status VARCHAR,
        classification VARCHAR,
        recalling_firm VARCHAR,
        product_description VARCHAR,
        reason_for_recall VARCHAR,
        distribution_pattern VARCHAR,
        report_date VARCHAR
    );
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS stg_cdc_chronic_disease (
        year_start VARCHAR,
        location_abbr VARCHAR,
        location_desc VARCHAR,
        topic VARCHAR,
        question VARCHAR,
        data_value DOUBLE,
        data_value_unit VARCHAR
    );
    ''')
    
    if close_after:
        conn.close()

def load_staging_data(hospice_df, surveillance_df=None, fda_events_df=None, fda_recalls_df=None, cdc_chronic_df=None, conn=None):
    close_after = False
    if conn is None:
        conn = get_duckdb_connection()
        close_after = True
        
    initialize_schema(conn)
    
    # 1. Hospice Data
    clean_hospice = hospice_df.copy()
    clean_hospice.columns = [c.lower() for c in clean_hospice.columns]
    conn.register('temp_hospice_df', clean_hospice)
    conn.execute('TRUNCATE TABLE stg_hospice_demographics;')
    conn.execute('''
        INSERT INTO stg_hospice_demographics
        SELECT 
            hospice_type,
            demographics,
            COALESCE(subgroup, 'Unknown') as subgroup,
            TRY_CAST(year AS INTEGER) as year,
            TRY_CAST(count AS INTEGER) as count
        FROM temp_hospice_df;
    ''')
    
    # 2. Surveillance
    if surveillance_df is not None and not surveillance_df.empty:
        conn.register('temp_surveillance_df', surveillance_df)
        conn.execute('TRUNCATE TABLE stg_public_health_surveillance;')
        conn.execute('''
            INSERT INTO stg_public_health_surveillance
            SELECT date, cases, deaths, source, fetched_at
            FROM temp_surveillance_df;
        ''')

    # 3. openFDA Adverse Events
    if fda_events_df is not None and not fda_events_df.empty:
        conn.register('temp_fda_events_df', fda_events_df)
        conn.execute('TRUNCATE TABLE stg_fda_adverse_events;')
        conn.execute('''
            INSERT INTO stg_fda_adverse_events
            SELECT * FROM temp_fda_events_df;
        ''')

    # 4. openFDA Recalls
    if fda_recalls_df is not None and not fda_recalls_df.empty:
        conn.register('temp_fda_recalls_df', fda_recalls_df)
        conn.execute('TRUNCATE TABLE stg_fda_recalls;')
        conn.execute('''
            INSERT INTO stg_fda_recalls
            SELECT * FROM temp_fda_recalls_df;
        ''')

    # 5. CDC Chronic Disease Indicators
    if cdc_chronic_df is not None and not cdc_chronic_df.empty:
        conn.register('temp_cdc_chronic_df', cdc_chronic_df)
        conn.execute('TRUNCATE TABLE stg_cdc_chronic_disease;')
        conn.execute('''
            INSERT INTO stg_cdc_chronic_disease
            SELECT * FROM temp_cdc_chronic_df;
        ''')
        
    print('All multi-source staging healthcare datasets loaded successfully into DuckDB.')
    if close_after:
        conn.close()

def execute_transformations(conn=None):
    close_after = False
    if conn is None:
        conn = get_duckdb_connection()
        close_after = True

    # Hospice Dimensional Models
    conn.execute('''
    CREATE OR REPLACE TABLE fct_hospice_discharges AS
    SELECT
     