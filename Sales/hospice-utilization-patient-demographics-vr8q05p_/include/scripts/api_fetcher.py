import os
import requests
import pandas as pd
import datetime

FDA_API_KEY = os.getenv('FDA_API_KEY', None)

def fetch_disease_surveillance_data():
    url = 'https://disease.sh/v3/covid-19/historical/usa?lastdays=30'
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        timeline = data.get('timeline', {})
        cases = timeline.get('cases', {})
        deaths = timeline.get('deaths', {})
        
        rows = []
        for date_str in cases:
            rows.append({
                'date': date_str,
                'cases': cases.get(date_str, 0),
                'deaths': deaths.get(date_str, 0),
                'source': 'Disease.sh Public API',
                'fetched_at': datetime.datetime.utcnow().isoformat()
            })
        return pd.DataFrame(rows)
    except Exception as e:
        print(f'Warning: Could not fetch from disease.sh API: {e}. Generating mock surveillance sample.')
        return pd.DataFrame([
            {'date': '1/1/24', 'cases': 102000000, 'deaths': 1170000, 'source': 'Fallback Open API', 'fetched_at': datetime.datetime.utcnow().isoformat()}
        ])

def fetch_openfda_adverse_events(limit=100):
    url = f"https://api.fda.gov/drug/event.json?limit={limit}"
    if FDA_API_KEY:
        url += f"&api_key={FDA_API_KEY}"
    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()
        results = res.json().get('results', [])
        records = []
        for r in results:
            patient = r.get('patient', {})
            reactions = [rx.get('reactionmeddrapt', '') for rx in patient.get('reaction', []) if rx.get('reactionmeddrapt')]
            drugs = [d.get('medicinalproduct', '') for d in patient.get('drug', []) if d.get('medicinalproduct')]
            
            records.append({
                'safety_report_id': r.get('safetyreportid', 'N/A'),
                'receive_date': r.get('receivedate', ''),