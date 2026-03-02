from flask import Flask, render_template, request

app = Flask(__name__)

# ✅ YAHAN YE CODE ADD KARNA HAI
def load_knowledge():
    knowledge = {}
    with open("data/knowledge.txt", "r") as file:
        lines = file.readlines()
        
    for i in range(0, len(lines), 3):
        question = lines[i].replace("Q: ", "").strip()
        answer = lines[i+1].replace("A: ", "").strip()
        knowledge[question.lower()] = answer
        
    return knowledge

knowledge_base = load_knowledge()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def chatbot_response():
    user_message = request.form["msg"].lower()

    for question in knowledge_base:
        if question in user_message:
            return knowledge_base[question]

    return "Sorry, I don't know this yet."

if __name__ == "__main__":
    app.run(debug=True)