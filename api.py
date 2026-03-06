from flask import Flask, jsonify, request
import bcrypt
import os
from dotenv import load_dotenv
import psycopg2
load_dotenv()

from modules.database import (
    get_prescriptions,
    get_interactions,
    get_sideeffects,
    get_user_email,
    insert_side_effect_log,
    insert_prescription,
    insert_interaction
)

from modules.pipeline import prescription_pipeline, symptom_pipeline
from modules.email_alert import send_email

app = Flask(__name__)

#  DATABASE CONNECTION 

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cur = conn.cursor()


# SIGNUP 

@app.route("/signup", methods=["POST"])
def signup():

    try:
        data = request.json
        name = data["name"]
        email = data["email"]
        password = data["password"]


        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        cur.execute(
            "INSERT INTO users(name,email,password) VALUES(%s,%s,%s) RETURNING user_id",
            (name, email, hashed_password)
        )

        user_id = cur.fetchone()[0]
        conn.commit()

        return jsonify({"message": "User created", "user_id": user_id})

    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500


#  LOGIN 

@app.route("/login", methods=["POST"])
def login():

    data = request.json
    email = data["email"]
    password = data["password"]

    cur.execute(
        "SELECT user_id, password FROM users WHERE email=%s",
        (email,)
    )

    user = cur.fetchone()

    if user:
        stored_hash = user[1].encode("utf-8")

        if bcrypt.checkpw(password.encode("utf-8"), stored_hash):
            return jsonify({"user_id": user[0]})

    return jsonify({"error": "Invalid email or password"}), 401


#  HOME 

@app.route("/")
def home():
    return jsonify({
        "message": "MedSafe AI Backend Running Successfully"
    })


#  PRESCRIPTION HISTORY 

@app.route("/history/prescriptions", methods=["GET"])
def prescriptions_api():

    user_id = request.args.get("user_id")
    data = get_prescriptions(user_id)

    result = [
        {
            "id": row[0],
            "ocr_text": row[1],
            "medicines": row[2]
        }
        for row in data
    ]

    return jsonify(result)


#  INTERACTION HISTORY 

@app.route("/history/interactions", methods=["GET"])
def interactions_api():

    user_id = request.args.get("user_id")
    data = get_interactions(user_id)

    result = [
        {
            "id": row[0],
            "medicines": row[1],
            "warnings": row[2]
        }
        for row in data
    ]

    return jsonify(result)


#  SIDE EFFECT HISTORY 

@app.route("/history/sideeffects", methods=["GET"])
def sideeffects_api():

    user_id = request.args.get("user_id")
    data = get_sideeffects(user_id)

    result = [
        {
            "id": row[0],
            "age": row[1],
            "gender": row[2],
            "medicines": row[3],
            "symptoms": row[4],
            "experience": row[5],
            "risk_percent": row[6],
            "risk_level": row[7]
        }
        for row in data
    ]

    return jsonify(result)


#  ANALYZE PRESCRIPTION 

@app.route("/analyze_prescription", methods=["POST"])
def analyze_prescription():

    file = request.files.get("image")
    user_id = request.form.get("user_id")

    if not file:
        return jsonify({"error": "No image uploaded"}), 400

    image_path = "uploaded_prescription.png"
    file.save(image_path)

    try:
        result = prescription_pipeline(image_path)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    ocr_text = result.get("ocr_text", "")
    medicines = result.get("medicines", [])
    warnings = result.get("warnings", [])

   
    insert_prescription(user_id, ocr_text, str(medicines))
    insert_interaction(user_id, str(medicines), str(warnings))

    return jsonify(result)


#  ANALYZE SYMPTOMS 

@app.route("/analyze_symptoms", methods=["POST"])
def analyze_symptoms_api():

    data = request.json

    symptoms = data["symptoms"]
    age = data["age"]
    gender = data["gender"]
    medicines = data["medicines"]
    experience = data["experience"]

    result = symptom_pipeline(
        symptoms,
        age,
        gender,
        medicines,
        experience
    )


    insert_side_effect_log(
        data.get("user_id"),
        age,
        gender,
        medicines,
        symptoms,
        experience,
        result.get("risk_percent", 0),
        result.get("risk_level", "LOW")
    )

    user_id = data.get("user_id")

    if result.get("risk_level") == "HIGH" and user_id:

        email = get_user_email(user_id)

        if email:
            send_email(email, result["risk_level"])
            print("High risk email sent")

    return jsonify(result)


#  RUN SERVER 

if __name__ == "__main__":
    app.run(debug=True)