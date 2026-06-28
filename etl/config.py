# import json
# import base64
# import os

# # ── API ───────────────────────────────────────────────────────────────────────
# PROJECT_CODE = "trade"
# FILIAL_ID    = "86401"
# TIMEOUT      = 30

# ENDPOINTS = {
#     "inventory":      "https://smartup.online/b/anor/mxsx/mr/inventory$export",
#     "natural_person": "https://smartup.online/b/anor/mxsx/mr/natural_person$export",
#     "orders":         "https://smartup.online/b/trade/txs/tdeal/order$export",
#     "inventory_price": "https://smartup.online/b/anor/api/v2/mkf/product_price$export",
#     "legal_entity": "https://smartup.online/b/anor/mxsx/mr/legal_person$export",
#     "persons_group": "https://smartup.online/b/anor/mxsx/mr/person_group$export",
#     "returns": "https://smartup.online/b/anor/mxsx/mdeal/return$export",
#     "visits": "https://smartup.online/b/trade/txs/tvt/visit$export",
#     "writeoff": "https://smartup.online/b/anor/mxsx/mkw/writeoff$export",
#     "return_to_supplier": "https://smartup.online/b/anor/mxsx/mkw/return$export",
#     "payment_from_client": "https://smartup.online/b/trade/txs/tcs/cashin$export",
#     "cash_operations": "https://smartup.online/b/anor/mxsx/mkcs/cash_operation$export",
#     "bank_statements": "https://smartup.online/b/anor/mxsx/mkcs/bank_operation$export",
# }

# # ── Database ──────────────────────────────────────────────────────────────────
# # DB_URL = "postgresql://postgres:40089@localhost:5432/smartup"
# import os
# DB_URL = os.getenv("DB_URL", "postgresql://postgres:163023930@localhost:5432/smartup")

# # import os
# # DB_URL = os.getenv("DB_URL", "postgresql://postgres:40089@host.docker.internal:5432/smartup")

# # ── Output ────────────────────────────────────────────────────────────────────
# OUTPUT_DIR = "CleanedData"


# def get_headers() -> dict:
#     with open("auth.json") as f:
#         auth = json.load(f)

#     token = base64.b64encode(
#         f"{auth['username']}:{auth['password']}".encode()
#     ).decode()

#     return {
#         "Authorization": f"Basic {token}",
#         "project_code":  PROJECT_CODE,
#         "filial_id":     FILIAL_ID,
#     }






# import json
# import base64
# import os

# # ── Xavfsiz papka manzillari (Docker va Airflow uchun) ───────────────
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# OUTPUT_DIR = os.path.join(BASE_DIR, "CleanedData")
# AUTH_PATH = os.path.join(BASE_DIR, "auth.json")

# os.makedirs(OUTPUT_DIR, exist_ok=True)

# # ── API ──────────────────────────────────────────────────────────────
# PROJECT_CODE = "trade"
# FILIAL_ID    = "86401"
# TIMEOUT      = 150  # Katta ma'lumotlar kelishi kechikkanida uzilib qolmasligi uchun

# # O'zingizga kerakli bo'lgan manzillar ro'yxati
# ENDPOINTS = {
#     "inventory":           "https://smartup.online/b/anor/mxsx/mr/inventory$export",
#     "natural_person":      "https://smartup.online/b/anor/mxsx/mr/natural_person$export",
#     "orders":              "https://smartup.online/b/trade/txs/tdeal/order$export",
#     "inventory_price":     "https://smartup.online/b/anor/api/v2/mkf/product_price$export",
#     "legal_entity":        "https://smartup.online/b/anor/mxsx/mr/legal_person$export",
#     "persons_group":       "https://smartup.online/b/anor/mxsx/mr/person_group$export",
#     "returns":             "https://smartup.online/b/anor/mxsx/mdeal/return$export",
#     "visits":              "https://smartup.online/b/trade/txs/tvt/visit$export",
#     "writeoff":            "https://smartup.online/b/anor/mxsx/mkw/writeoff$export",
#     "return_to_supplier":  "https://smartup.online/b/anor/mxsx/mkw/return$export",
#     "payment_from_client": "https://smartup.online/b/trade/txs/tcs/cashin$export",
#     "cash_operations":     "https://smartup.online/b/anor/mxsx/mkcs/cash_operation$export",
#     "bank_statements":     "https://smartup.online/b/anor/mxsx/mkcs/bank_operation$export",
# }

# # ── Database ─────────────────────────────────────────────────────────
# # Docker-compose.yml faylidan avtomatik parollarni ushlab oladi
# DB_URL = os.getenv("DB_URL", "postgresql://admin:secret123@postgres:5432/mydb")
# DB_HOST = os.getenv("postgresql://postgres:163023930@postgres:5432/mydb")
# def get_headers() -> dict:
#     with open(AUTH_PATH) as f:
#         auth = json.load(f)

#     token = base64.b64encode(
#         f"{auth['username']}:{auth['password']}".encode()
#     ).decode()

#     return {
#         "Authorization": f"Basic {token}",
#         "project_code":  PROJECT_CODE,
#         "filial_id":     FILIAL_ID,
#     }






# import json
# import base64
# import os

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# OUTPUT_DIR = os.path.join(BASE_DIR, "CleanedData")
# AUTH_PATH = os.path.join(BASE_DIR, "auth.json")

# os.makedirs(OUTPUT_DIR, exist_ok=True)

# PROJECT_CODE = "trade"
# FILIAL_ID = "86401"
# TIMEOUT = 150

# ENDPOINTS = {
#     "inventory": "https://smartup.online/b/anor/mxsx/mr/inventory$export",
#     "natural_person": "https://smartup.online/b/anor/mxsx/mr/natural_person$export",
#     "orders": "https://smartup.online/b/trade/txs/tdeal/order$export",
#     "inventory_price": "https://smartup.online/b/anor/api/v2/mkf/product_price$export",
#     "legal_entity": "https://smartup.online/b/anor/mxsx/mr/legal_person$export",
#     "persons_group": "https://smartup.online/b/anor/mxsx/mr/person_group$export",
#     "returns": "https://smartup.online/b/anor/mxsx/mdeal/return$export",
#     "visits": "https://smartup.online/b/trade/txs/tvt/visit$export",
#     "writeoff": "https://smartup.online/b/anor/mxsx/mkw/writeoff$export",
#     "return_to_supplier": "https://smartup.online/b/anor/mxsx/mkw/return$export",
#     "payment_from_client": "https://smartup.online/b/trade/txs/tcs/cashin$export",
#     "cash_operations": "https://smartup.online/b/anor/mxsx/mkcs/cash_operation$export",
#     "bank_statements": "https://smartup.online/b/anor/mxsx/mkcs/bank_operation$export",
# }

# # 🔥 LOCAL POSTGRES
# DB_URL = "postgresql://postgres:163023930@localhost:5432/etl"


# def get_headers() -> dict:
#     with open(AUTH_PATH) as f:
#         auth = json.load(f)

#     token = base64.b64encode(
#         f"{auth['username']}:{auth['password']}".encode()
#     ).decode()

#     return {
#         "Authorization": f"Basic {token}",
#         "project_code": PROJECT_CODE,
#         "filial_id": FILIAL_ID,
#     }










import json
import base64
import os

# ── Papka sozlamalari ──────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "CleanedData")
AUTH_PATH = os.path.join(BASE_DIR, "auth.json")

# Papka yo'qligini tekshirish va yaratish
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── API Sozlamalari ───────────────────────────────────────────────
PROJECT_CODE = "trade"
FILIAL_ID    = "86401"
TIMEOUT      = 150  # Katta ma'lumotlar uchun kutish vaqti

ENDPOINTS = {
    "inventory": "https://smartup.online/b/anor/mxsx/mr/inventory$export",
    "natural_person": "https://smartup.online/b/anor/mxsx/mr/natural_person$export",
    "orders": "https://smartup.online/b/trade/txs/tdeal/order$export",
    "inventory_price": "https://smartup.online/b/anor/api/v2/mkf/product_price$export",
    "legal_entity": "https://smartup.online/b/anor/mxsx/mr/legal_person$export",
    "persons_group": "https://smartup.online/b/anor/mxsx/mr/person_group$export",
    "returns": "https://smartup.online/b/anor/mxsx/mdeal/return$export",
    "visits": "https://smartup.online/b/trade/txs/tvt/visit$export",
    "writeoff": "https://smartup.online/b/anor/mxsx/mkw/writeoff$export",
    "return_to_supplier": "https://smartup.online/b/anor/mxsx/mkw/return$export",
    "payment_from_client": "https://smartup.online/b/trade/txs/tcs/cashin$export",
    "cash_operations": "https://smartup.online/b/anor/mxsx/mkcs/cash_operation$export",
    "bank_statements": "https://smartup.online/b/anor/mxsx/mkcs/bank_operation$export",
}

# ── Database Sozlamalari (Local Postgres) ──────────────────────────
# Airflow konteyneridan kompyuterga ulanish uchun 'host.docker.internal' ishlatamiz
DB_USER = "postgres"
DB_PASS = "163023930"
DB_HOST = "host.docker.internal"
DB_PORT = "5432"
DB_NAME = "etl"

# Ulanish qatori (Connection String)
DB_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# ── Authentication ────────────────────────────────────────────────
def get_headers() -> dict:
    try:
        with open(AUTH_PATH) as f:
            auth = json.load(f)
    except FileNotFoundError:
        raise Exception(f"auth.json fayli topilmadi: {AUTH_PATH}")

    token = base64.b64encode(
        f"{auth['username']}:{auth['password']}".encode()
    ).decode()

    return {
        "Authorization": f"Basic {token}",
        "project_code":  PROJECT_CODE,
        "filial_id":     FILIAL_ID,
    }   