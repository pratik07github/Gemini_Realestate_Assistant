from flask import Flask, render_template, request
import google.generativeai as genai

app = Flask(__name__)


genai.configure(api_key="AIzaSyDV2RMFJEHFF3BZ3f_cS0KBHJb9rqqj4Og")


model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html")
    else:
        # Collect form data
        location = request.form.get("location")
        budget = request.form.get("budget")
        goal = request.form.get("goal")


        prompt = (
            f"You are an AI Real Estate Advisor. "
            f"The user is looking for properties in {location} "
            f"with a budget of ₹{budget}. "
            f"Their goal is {goal}. "
            f"Provide insights on market trends, investment risks, "
            f"and best property types to consider. "
            f"Return the result formatted in clean HTML paragraphs with bullet points."
        )

        try:

            response = model.generate_content(prompt)
            output = response.text

        except Exception as e:

            output = f"""
            <p class='error'>⚠️ Model busy or request failed. Please retry later.</p>
            <p style='color:#ff6b6b; font-size:14px;'>{e}</p>
            """

        return render_template("result.html", result=output)

if __name__ == "__main__":
    app.run(debug=True)
