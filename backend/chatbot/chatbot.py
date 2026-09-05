import os
import re
import mysql.connector


# ==========================================
# DATABASE CONNECTION
# ==========================================

def connect_database():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME")
    )


# ==========================================
# TEXT PREPROCESSING
# ==========================================

def preprocess(message):
    message = message.lower()
    message = re.sub(r"[^\w\s]", "", message)
    return message


# ==========================================
# FIND INTENT
# ==========================================

def find_intent(message):

    message = preprocess(message)

    db = connect_database()
    cursor = db.cursor()

    query = """
        SELECT i.intent_name, r.keyword
        FROM intents i
        JOIN rules r ON i.id = r.intent_id
    """

    cursor.execute(query)
    rules = cursor.fetchall()

    cursor.close()
    db.close()

    best_intent = None
    best_score = 0

    for intent, keyword in rules:

        if keyword.lower() in message:

            if len(keyword) > best_score:
                best_score = len(keyword)
                best_intent = intent

    return best_intent


# ==========================================
# GET RESPONSE
# ==========================================

def get_response(message):

    intent = find_intent(message)

    if intent is None:
        return "Sorry, I don't understand. Please ask about courses, admission, fees, departments, library, exams, hostel, transport or contact information."

    db = connect_database()
    cursor = db.cursor()

    # First check for information in college_info
    query = """
        SELECT information
        FROM college_info
        WHERE category = %s
        LIMIT 1
    """

    cursor.execute(query, (intent.title(),))
    result = cursor.fetchone()

    if result:
        response = result[0]
    else:
        # If no college information exists, use predefined response
        query = """
            SELECT response_text
            FROM responses r
            JOIN intents i ON r.intent_id = i.id
            WHERE i.intent_name = %s
            LIMIT 1
        """

        cursor.execute(query, (intent,))

        result = cursor.fetchone()

        if result:
            response = result[0]
        else:
            response = "Sorry, I don't have information about that."

    cursor.close()
    db.close()

    return response


# ==========================================
# CHATBOT
# ==========================================

if __name__ == "__main__":

    print("\n================================")
    print("       COLLEGEASSIST CHATBOT")
    print("================================")
    print("Type 'bye' to exit.\n")

    while True:

        user_message = input("You: ")

        if not user_message.strip():
            print("Bot: Please enter a question.")
            continue

        response = get_response(user_message)

        print("Bot:", response)

        if find_intent(user_message) == "GOODBYE":
            break
