# # import pandas as pd
# # from sqlalchemy import create_engine

# # from config import DB_URL


# # def save_to_db(df: pd.DataFrame, table: str) -> None:
# #     """
# #     DataFrame ni PostgreSQL ga yuklaydi.
# #     Jadval mavjud bo'lsa — o'chirib qaytadan yaratadi.

# #     df    — yuklanadigan DataFrame
# #     table — jadval nomi (masalan: "products")
# #     """
# #     if df.empty:
# #         print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
# #         return

# #     engine = create_engine(DB_URL)
# #     df.to_sql(table, engine, if_exists="replace", index=False)
# #     print(f"[DB] '{table}' — {len(df)} ta qator yuklandi.")

# import pandas as pd
# from sqlalchemy import create_engine, text
# from config import DB_URL


# def save_to_db(df: pd.DataFrame, table: str) -> None:
#     """
#     Upsert: yangi ma'lumot qo'shadi, mavjudini yangilaydi, eskisini saqlab qoladi.
#     """
#     if df.empty:
#         print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
#         return

#     engine = create_engine(DB_URL)

#     # 1. Temp jadvalga yozamiz
#     temp_table = f"_temp_{table}"
#     df.to_sql(temp_table, engine, if_exists="replace", index=False)

#     # 2. Ustun nomlarini olamiz
#     columns = ", ".join([f'"{c}"' for c in df.columns])

#     # 3. Upsert — temp dan asosiy jadvalga
#     with engine.begin() as conn:
#         # Asosiy jadval yo'q bo'lsa yaratamiz
#         conn.execute(text(f"""
#             CREATE TABLE IF NOT EXISTS "{table}" AS
#             SELECT * FROM "{temp_table}" WHERE 1=0;
#         """))

#         # Upsert (INSERT ... ON CONFLICT DO NOTHING)
#         conn.execute(text(f"""
#             INSERT INTO "{table}" ({columns})
#             SELECT {columns} FROM "{temp_table}"
#             ON CONFLICT DO NOTHING;
#         """))

#         # Temp jadvalni o'chiramiz
#         conn.execute(text(f'DROP TABLE IF EXISTS "{temp_table}";'))

#     print(f"[DB] '{table}' — {len(df)} ta qator yuklandi.")



# import pandas as pd
# from sqlalchemy import create_engine, text
# from config import DB_URL

# def save_to_db(df: pd.DataFrame, table: str, unique_col: str = None) -> None:
#     """
#     Upsert (O'chirib-Qo'shish usuli): Yangi ma'lumot kelganda eskisini o'chiradi va yangisini yozadi,
#     yo'q bo'lsa shunchaki qo'shadi. Tarixni xavfsiz saqlaydi.
#     """
#     if df.empty:
#         print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
#         return

#     engine = create_engine(DB_URL)
#     temp_table = f"_temp_{table}"

#     # 1. Barcha kelgan ma'lumotlarni vaqtinchalik (temp) jadvalga yozamiz
#     df.to_sql(temp_table, engine, if_exists="replace", index=False)

#     columns = ", ".join([f'"{c}"' for c in df.columns])

#     with engine.begin() as conn:
#         # 2. Asosiy jadval yo'q bo'lsa, uni vaqtinchalik jadvalga qarab nusxalab yaratamiz (ichi bo'sh holatda)
#         conn.execute(text(f"""
#             CREATE TABLE IF NOT EXISTS "{table}" AS
#             SELECT * FROM "{temp_table}" WHERE 1=0;
#         """))

#         # 3. Asosiy jadvaldan takrorlangan (yangilanishi kerak bo'lgan) eski qatorlarni o'chiramiz
#         # Bu qadam "ON CONFLICT DO UPDATE" ni o'rnini xavfsiz bosadi.
#         conn.execute(text(f"""
#             DELETE FROM "{table}"
#             WHERE "{unique_col}" IN (SELECT "{unique_col}" FROM "{temp_table}");
#         """))

#         # 4. Vaqtinchalik jadvaldagi yangi ma'lumotlarni asosiy jadvalga tushiramiz
#         conn.execute(text(f"""
#             INSERT INTO "{table}" ({columns})
#             SELECT {columns} FROM "{temp_table}";
#         """))

#         # 5. Vaqtinchalik (temp) jadvalni o'chirib, "izimizni tozalaymiz"
#         conn.execute(text(f'DROP TABLE IF EXISTS "{temp_table}";'))

#     print(f"[DB] '{table}' — {len(df)} ta qator muvaffaqiyatli yuklandi.")
















# import pandas as pd
# from sqlalchemy import create_engine, text
# import uuid

# def save_to_db(df: pd.DataFrame, table: str, unique_col: str = None) -> None:
#     """
#     Upsert (safe delete + insert).
#     Agar unique_col berilmasa → faqat insert qiladi.
#     """

#     if df.empty:
#         print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
#         return

#     engine = create_engine(DB_URL)

#     # unique bo'lmasa oddiy append
#     if not unique_col:
#         df.to_sql(table, engine, if_exists="append", index=False)
#         print(f"[DB] '{table}' — {len(df)} ta qator qo'shildi (append).")
#         return

#     temp_table = f"_temp_{table}_{uuid.uuid4().hex[:8]}"

#     # 1. temp tablega yozish
#     df.to_sql(temp_table, engine, if_exists="replace", index=False)

#     columns = ", ".join([f'"{c}"' for c in df.columns])

#     with engine.begin() as conn:

#         # 2. asosiy jadval yo‘q bo‘lsa yaratish (safe version)
#         conn.execute(text(f"""
#             CREATE TABLE IF NOT EXISTS "{table}" AS
#             SELECT * FROM "{temp_table}" LIMIT 0;
#         """))

#         # 3. faqat unique_col mavjud bo'lsa delete qilamiz
#         if unique_col in df.columns:

#             conn.execute(text(f"""
#                 DELETE FROM "{table}"
#                 WHERE "{unique_col}" IN (
#                     SELECT "{unique_col}" FROM "{temp_table}"
#                 );
#             """))

#         # 4. insert
#         conn.execute(text(f"""
#             INSERT INTO "{table}" ({columns})
#             SELECT {columns} FROM "{temp_table}";
#         """))

#         # 5. temp cleanup
#         conn.execute(text(f'DROP TABLE IF EXISTS "{temp_table}";'))

#     print(f"[DB] '{table}' — {len(df)} ta qator yuklandi (upsert).")





# import pandas as pd
# import psycopg2
# from config import DB_HOST

# def save_to_db(df: pd.DataFrame, table: str) -> None:
#     if df.empty:
#         print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
#         return

#     conn = psycopg2.connect(
#         host=DB_HOST,
#         port=5432,
#         dbname="smartup",
#         user="postgres",
#         password="karimov1222"
#     )
#     cur = conn.cursor()

#     # Таблицаны ўчириб янгисини яратамиз
#     columns = ", ".join([f'"{c}" TEXT' for c in df.columns])
#     cur.execute(f'DROP TABLE IF EXISTS "{table}"')
#     cur.execute(f'CREATE TABLE "{table}" ({columns})')

#     # Маълумотларни юклаймиз
#     rows = [tuple(str(v) if v is not None else None for v in row) for row in df.itertuples(index=False)]
#     placeholders = ", ".join(["%s"] * len(df.columns))
#     cur.executemany(f'INSERT INTO "{table}" VALUES ({placeholders})', rows)

#     conn.commit()
#     cur.close()
#     conn.close()
#     print(f"[DB] '{table}' — {len(df)} ta qator yuklandi.")







# import pandas as pd
# from sqlalchemy import create_engine
# from config import DB_URL


# def save_to_db(df: pd.DataFrame, table: str, unique_col: str = None) -> None:
#     if df.empty:
#         print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
#         return

#     engine = create_engine(DB_URL)

#     # temp table
#     temp_table = f"_temp_{table}"

#     df.to_sql(temp_table, engine, if_exists="replace", index=False)

#     columns = ", ".join([f'"{c}"' for c in df.columns])

#     with engine.begin() as conn:

#         conn.execute(f'''
#             CREATE TABLE IF NOT EXISTS "{table}" AS
#             SELECT * FROM "{temp_table}" WHERE 1=0;
#         ''')

#         if unique_col:
#             conn.execute(f'''
#                 DELETE FROM "{table}"
#                 WHERE "{unique_col}" IN (
#                     SELECT "{unique_col}" FROM "{temp_table}"
#                 );
#             ''')

#         conn.execute(f'''
#             INSERT INTO "{table}" ({columns})
#             SELECT {columns} FROM "{temp_table}";
#         ''')

#         conn.execute(f'DROP TABLE IF EXISTS "{temp_table}";')

#     print(f"[DB] '{table}' — {len(df)} ta qator yuklandi.")





























import pandas as pd
from sqlalchemy import create_engine
from config import DB_URL

# Engine ni funksiyadan tashqarida bir marta yaratamiz
engine = create_engine(DB_URL)

def save_to_db(df: pd.DataFrame, table: str, unique_col: str = None) -> None:
    if df.empty:
        print(f"[SKIP] '{table}' bo'sh, o'tkazib yuborildi.")
        return

    # temp table nomi
    temp_table = f"_temp_{table}"

    # 1. Temp jadvalga yozish (chunksize qo'shildi)
    df.to_sql(temp_table, engine, if_exists="replace", index=False, chunksize=1000)

    columns = ", ".join([f'"{c}"' for c in df.columns])

    # 2. Asosiy amaliyotlar
    with engine.begin() as conn:
        # Jadval yo'q bo'lsa yaratish
        conn.execute(f'''
            CREATE TABLE IF NOT EXISTS "{table}" AS
            SELECT * FROM "{temp_table}" WHERE 1=0;
        ''')

        # Agar unique_col bo'lsa, avval eski yozuvni o'chiramiz
        if unique_col:
            conn.execute(f'''
                DELETE FROM "{table}"
                WHERE "{unique_col}" IN (
                    SELECT "{unique_col}" FROM "{temp_table}"
                );
            ''')

        # Yangi ma'lumotlarni qo'shish
        conn.execute(f'''
            INSERT INTO "{table}" ({columns})
            SELECT {columns} FROM "{temp_table}";
        ''')

        # Temp jadvalni o'chirish
        conn.execute(f'DROP TABLE IF EXISTS "{temp_table}";')

    print(f"[DB] '{table}' — {len(df)} ta qator yuklandi.")