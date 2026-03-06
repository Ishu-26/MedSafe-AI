import psycopg2
import os
import bcrypt
from dotenv import load_dotenv
load_dotenv()

# Database Connection Function
def get_connection():

    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

def create_user(email, password):

    conn = get_connection()
    cur = conn.cursor()

    # HASH PASSWORD
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    try:
        cur.execute(
            "INSERT INTO users (email, password) VALUES (%s, %s) RETURNING user_id",
            (email, hashed_password.decode("utf-8"))
        )

        user_id = cur.fetchone()[0]
        conn.commit()

        return user_id

    except:
        conn.rollback()
        return None
    

# Save Side Effects

def save_side_effect(age, gender, medicines,
                     symptoms, experience,
                     risk_percent, risk_level):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO side_effect_logs
    (age,gender,medicines,symptoms,
     experience,risk_percent,risk_level)

    VALUES(%s,%s,%s,%s,%s,%s,%s)

    """,

    (age, gender, str(medicines),
     symptoms, experience,
     risk_percent, risk_level))

    conn.commit()

    cursor.close()
    conn.close()


# Save OCR

def save_prescription(text, medicines):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO prescriptions
    (ocr_text,medicines)

    VALUES(%s,%s)

    """,

    (text, str(medicines)))

    conn.commit()

    cursor.close()
    conn.close()


# Save Interactions

def save_interactions(medicines, warnings):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO interaction_logs
    (medicines,warnings)

    VALUES(%s,%s)

    """,

    (str(medicines), str(warnings)))

    conn.commit()

    cursor.close()
    conn.close()


# GET Prescription History

def get_prescriptions(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM prescriptions
    WHERE user_id=%s
    ORDER BY id DESC
    """, (user_id,))

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data


# GET Interaction History

def get_interactions(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM interaction_logs
    WHERE user_id=%s
    ORDER BY id DESC
    """, (user_id,))

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data


# GET Side Effect History

def get_sideeffects(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM side_effect_logs
    WHERE user_id=%s
    ORDER BY id DESC
    """, (user_id,))

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data


# Fetch User Email

def get_user_email(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT email FROM users
    WHERE user_id=%s
    """, (user_id,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        return result[0]

    return None



# Insert Side Effect Log

def insert_side_effect_log(user_id, age, gender, medicines, symptoms, experience, risk_percent, risk_level):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO side_effect_logs
        (user_id,age, gender, medicines, symptoms, experience, risk_percent, risk_level)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, (user_id, age, gender, medicines, symptoms, experience, risk_percent, risk_level))

    conn.commit()
    cur.close()
    conn.close()



# Insert Prescription

def insert_prescription(user_id, ocr_text, medicines):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO prescriptions
        (user_id,ocr_text, medicines)
        VALUES (%s,%s,%s)
    """, (user_id, ocr_text, medicines))

    conn.commit()
    cur.close()
    conn.close()



# Insert Interaction

def insert_interaction(user_id, medicines, warnings):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO interaction_logs
        (user_id,medicines, warnings)
        VALUES (%s,%s,%s)
    """, (user_id, medicines, warnings))

    conn.commit()
    cur.close()
    conn.close()