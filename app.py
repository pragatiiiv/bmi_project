from flask import Flask, render_template, request

app = Flask(__name__)

def get_bmi_data(bmi, gender):
    # Adjust tip slightly based on gender to show the AI is paying attention
    gender_tip = "Tip: Ensure adequate iron and calcium intake." if gender == "female" else "Tip: Ensure adequate protein intake for muscle maintenance."

    if bmi < 18.5:
        category = "Underweight"
        diet = f"""You need to gain healthy weight 💪
        
🍳 Breakfast: Banana + milk + peanut butter / oats
🍛 Lunch: Roti + sabzi + dal + rice
🍲 Dinner: Paneer / eggs + roti

{gender_tip}"""
    elif bmi < 25:
        category = "Normal"
        diet = f"""Great! Your BMI is healthy 😊
        
🍳 Breakfast: Poha / oats / eggs
🍛 Lunch: Roti + dal + sabzi + salad
🍲 Dinner: Light khichdi / grilled chicken

{gender_tip}"""
    elif bmi < 30:
        category = "Overweight"
        diet = f"""Let's improve your fitness ⚠️
        
🍳 Breakfast: Oats / boiled eggs / green tea
🍛 Lunch: 2 roti + sabzi + dal (portion control)
🍲 Dinner: Salad / clear soup
🚫 Avoid: Junk food, sugary drinks

{gender_tip}"""
    else:
        category = "Obese"
        diet = f"""Focus on health seriously 🚨
        
🍳 Breakfast: Fruits + oats / warm water with lemon
🍛 Lunch: 1–2 roti + lots of vegetables
🍲 Dinner: Soup / salad (light meals)
🚫 Avoid: Fried food, refined sugar

{gender_tip}"""

    return category, diet


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/bmi', methods=['GET', 'POST'])
def bmi():
    result = None

    if request.method == 'POST':
        # Added step="any" support by using float
        weight = float(request.form['weight'])
        height = float(request.form['height']) / 100
        gender = request.form['gender']

        bmi = round(weight / (height ** 2), 2)
        category, diet = get_bmi_data(bmi, gender)

        result = f"""📊 BMI Report Generated

Your BMI: {bmi}
Category: {category}

🧠 AI Recommendation:
{diet}"""

    return render_template('bmi.html', result=result)


@app.route('/diet')
def diet():
    return render_template('diet.html')


@app.route('/tips')
def tips():
    return render_template('tips.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)