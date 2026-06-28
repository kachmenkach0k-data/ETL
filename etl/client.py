import requests
import pandas as pd

from config import TIMEOUT

def fetch(url: str, headers: dict, key: str, body: dict = None) -> pd.DataFrame:
    print(f"[FETCH] {url}")

    # Xavfsiz POST so'rovi va body or {} bilan
    response = requests.post(url, headers=headers, json=body or {}, timeout=TIMEOUT)

    # Airflow xatoni to'g'ri tushunishi uchun sys.exit(1) o'rniga Exception otamiz
    if response.status_code != 200:
        raise Exception(f"[XATO] Status: {response.status_code} — {response.text}")

    records = response.json().get(key) or []
    print(f"[OK] {len(records)} ta yozuv olindi")

    if not records:
        return pd.DataFrame()

    return pd.json_normalize(records)

def fetch_raw(url: str, headers: dict, key: str, body: dict = None) -> list:
    print(f"[FETCH] {url}")

    response = requests.post(url, headers=headers, json=body or {}, timeout=TIMEOUT)

    if response.status_code != 200:
        raise Exception(f"[XATO] Status: {response.status_code} — {response.text}")

    records = response.json().get(key) or []
    print(f"[OK] {len(records)} ta yozuv olindi")

    return records
