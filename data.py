from flask import Flask,render_template,request
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()
import os
app = Flask(__name__)
#configure LLM(gemini example)
genai.configure(api_key = os.getenv("api"))
model = genai.GenerativeModel("models/gemini-flash-latest")
@app.route("/",methods = ["GET","POST"])
def home():
    response_text = " "
    if request.method =="POST":
        user_question = request.form["question"]
        response = model.generate_content(user_question)
        response_text = response.text
    return render_template("hai.html",answer = response_text)
if __name__ =="__main__":
    app.run(debug=True)