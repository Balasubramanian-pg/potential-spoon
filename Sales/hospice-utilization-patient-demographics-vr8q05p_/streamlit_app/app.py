import streamlit as st
import pandas as pd
import plotly.express as px
import os
import duckdb

st.set_page_config(
    page_title="US Healthcare Intelligence | Multi-Source ELT",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 US Healthcare Intelligence Platform")
st.markdown("""
*An open-source, free healthcare ELT pipeline powered by **Apache Airflow**, **openFDA**, **CDC**, **DuckDB**, and **Streamlit**.*
""")

db_path = os.getenv('DUCKDB_PATH', 'include/data/healthcare_analytics.duckdb')

@st.cache_data(ttl=60)
def load_all_healthcare_data():
    if not os.path.exists(db_path):
        return {}
    conn = duckdb.connect(db_path, read_only=True)
    data = {
        'fct_hospice': conn.execute("SELECT * FROM fct_hospice_discharges").df(),
        'trends': conn.execute("SELECT * FROM agg_annual_hospice_trends").df(),
        'demo': conn.execute("SELECT * FROM agg_demographic_distribution").df(),
        'county': conn.execute("SELECT * FROM agg_county_hospice_utilization").df(),
        'fda_events': conn.execute("SELECT * FROM stg_fda_adverse_events").df(),
        'fda_reactions': conn.execute("SELECT * FROM agg_fda_top_adverse_reactions").df(),
        'fda_recalls': conn.execute("SELECT * FROM stg_fda_recalls").df(),
        'fda_recall_summary': conn.execute("SELECT * FROM agg_fda_recalls_by_class").df(),
        'cdc_chronic': conn.execute("SELECT * FROM stg_cdc_chronic_disease").df(),
        'cdc_summary': conn.execute("SELECT * FROM agg_cdc_chronic_topic_summary").df(),
        'surveillance': conn.execute("SELECT * FROM stg_public_health_surveillance").df()
    }
    conn.close()
    return data

data = load_all_healthcare_data()

if not data:
    st.error(f"DuckDB database not found at {db_path}. Please run `python run_local_pipeline.py` first!")
    st.stop()

# Top KPI Header
c1, c2, c3, c4, c5 = st.columns(5)
total_discharges = int(data['trends']['total_discharges'].sum())
fda_event_count = len(data['fda_events'])
fda_recall_count = len(data['fda_recalls'])
cdc_indicator_count = len(data['cdc_chronic'])

c1.metric(label="Hospice Discharges", value=f"{total_discharges:,}")
c2.metric(label="FDA Adverse Events", value=f"{fda_event_count:,}")
c3.metric(label="FDA Drug Recalls", value=f"{fda_recall_count:,}")
c4.metric(label="CDC Chronic Indicators", value=f"{cdc_indicator_count:,}")
c5.metric(label="Pipeline Health", value="Active / Fresh")

st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.