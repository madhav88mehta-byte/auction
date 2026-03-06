from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
# A secret key is required to use session variables (to keep users logged in)
app.secret_key = 'super_secret_key_ipl'

# Mock database to store users and players in memory
users = {}
players = [
    {"id": 1, "name": "MS Dhoni", "role": "Wicketkeeper", "base_price": 200, "team": None},
    {"id": 2, "name": "Virat Kohli", "role": "Batsman", "base_price": 200, "team": None},
    {"id": 3, "name": "Rohit Sharma", "role": "Batsman", "base_price": 200, "team": None},
    {"id": 4, "name": "Jasprit Bumrah", "role": "Bowler", "base_price": 200, "team": None},
    {"id": 5, "name": "Hardik Pandya", "role": "All-Rounder", "base_price": 150, "team": None},
    {"id": 6, "name": "Suryakumar Yadav", "role": "Batsman", "base_price": 150, "team": None},
    {"id": 7, "name": "Rishabh Pant", "role": "Wicketkeeper", "base_price": 150, "team": None},
    {"id": 8, "name": "KL Rahul", "role": "Wicketkeeper", "base_price": 150, "team": None},
    {"id": 9, "name": "Shubman Gill", "role": "Batsman", "base_price": 150, "team": None},
    {"id": 10, "name": "Ravindra Jadeja", "role": "All-Rounder", "base_price": 200, "team": None},
    {"id": 11, "name": "Pat Cummins", "role": "All-Rounder", "base_price": 200, "team": None},
    {"id": 12, "name": "Mitchell Starc", "role": "Bowler", "base_price": 200, "team": None},
    {"id": 13, "name": "Rashid Khan", "role": "Bowler", "base_price": 200, "team": None},
    {"id": 14, "name": "Jos Buttler", "role": "Wicketkeeper", "base_price": 200, "team": None},
    {"id": 15, "name": "Glenn Maxwell", "role": "All-Rounder", "base_price": 200, "team": None},
    {"id": 16, "name": "Trent Boult", "role": "Bowler", "base_price": 150, "team": None},
    {"id": 17, "name": "David Warner", "role": "Batsman", "base_price": 150, "team": None},
    {"id": 18, "name": "Faf du Plessis", "role": "Batsman", "base_price": 150, "team": None},
    {"id": 19, "name": "Sunil Narine", "role": "All-Rounder", "base_price": 150, "team": None},
    {"id": 20, "name": "Andre Russell", "role": "All-Rounder", "base_price": 150, "team": None},
    {"id": 21, "name": "Sanju Samson", "role": "Wicketkeeper", "base_price": 150, "team": None},
    {"id": 22, "name": "Ishan Kishan", "role": "Wicketkeeper", "base_price": 100, "team": None},
    {"id": 23, "name": "Shreyas Iyer", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 24, "name": "Mohammed Siraj", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 25, "name": "Mohammed Shami", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 26, "name": "R Ashwin", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 27, "name": "Yuzvendra Chahal", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 28, "name": "Kuldeep Yadav", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 29, "name": "Axar Patel", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 30, "name": "Ruturaj Gaikwad", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 31, "name": "Yashasvi Jaiswal", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 32, "name": "Rinku Singh", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 33, "name": "Nicholas Pooran", "role": "Wicketkeeper", "base_price": 150, "team": None},
    {"id": 34, "name": "Quinton de Kock", "role": "Wicketkeeper", "base_price": 150, "team": None},
    {"id": 35, "name": "Heinrich Klaasen", "role": "Wicketkeeper", "base_price": 150, "team": None},
    {"id": 36, "name": "Marcus Stoinis", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 37, "name": "Cameron Green", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 38, "name": "Sam Curran", "role": "All-Rounder", "base_price": 150, "team": None},
    {"id": 39, "name": "Liam Livingstone", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 40, "name": "Tim David", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 41, "name": "Devon Conway", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 42, "name": "Matheesha Pathirana", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 43, "name": "Kagiso Rabada", "role": "Bowler", "base_price": 150, "team": None},
    {"id": 44, "name": "Anrich Nortje", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 45, "name": "Lockie Ferguson", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 46, "name": "Jofra Archer", "role": "Bowler", "base_price": 200, "team": None},
    {"id": 47, "name": "Wanindu Hasaranga", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 48, "name": "Maheesh Theekshana", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 49, "name": "Deepak Chahar", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 50, "name": "Bhuvneshwar Kumar", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 51, "name": "Arshdeep Singh", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 52, "name": "Umran Malik", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 53, "name": "Ravi Bishnoi", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 54, "name": "Rahul Chahar", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 55, "name": "Varun Chakaravarthy", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 56, "name": "Washington Sundar", "role": "All-Rounder", "base_price": 50, "team": None},
    {"id": 57, "name": "Shivam Dube", "role": "All-Rounder", "base_price": 50, "team": None},
    {"id": 58, "name": "Nitish Rana", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 59, "name": "Venkatesh Iyer", "role": "All-Rounder", "base_price": 50, "team": None},
    {"id": 60, "name": "Deepak Hooda", "role": "All-Rounder", "base_price": 50, "team": None},
    {"id": 61, "name": "Krunal Pandya", "role": "All-Rounder", "base_price": 50, "team": None},
    {"id": 62, "name": "Rahul Tripathi", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 63, "name": "Prithvi Shaw", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 64, "name": "Mayank Agarwal", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 65, "name": "Shikhar Dhawan", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 66, "name": "Jonny Bairstow", "role": "Wicketkeeper", "base_price": 100, "team": None},
    {"id": 67, "name": "Harry Brook", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 68, "name": "Aiden Markram", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 69, "name": "David Miller", "role": "Batsman", "base_price": 100, "team": None},
    {"id": 70, "name": "Rovman Powell", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 71, "name": "Shimron Hetmyer", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 72, "name": "Jason Holder", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 73, "name": "Daryl Mitchell", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 74, "name": "Mitchell Marsh", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 75, "name": "Moeen Ali", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 76, "name": "Ben Stokes", "role": "All-Rounder", "base_price": 200, "team": None},
    {"id": 77, "name": "Chris Woakes", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 78, "name": "Mark Wood", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 79, "name": "Mustafizur Rahman", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 80, "name": "Shakib Al Hasan", "role": "All-Rounder", "base_price": 100, "team": None},
    {"id": 81, "name": " রহমানullah Gurbaz", "role": "Wicketkeeper", "base_price": 50, "team": None},
    {"id": 82, "name": "Naveen-ul-Haq", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 83, "name": "Fazalhaq Farooqi", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 84, "name": "Noor Ahmad", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 85, "name": "Sai Sudharsan", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 86, "name": "Tilak Varma", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 87, "name": "Nehal Wadhera", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 88, "name": "Dhruv Jurel", "role": "Wicketkeeper", "base_price": 20, "team": None},
    {"id": 89, "name": "Jitesh Sharma", "role": "Wicketkeeper", "base_price": 20, "team": None},
    {"id": 90, "name": "Prabhsimran Singh", "role": "Wicketkeeper", "base_price": 20, "team": None},
    {"id": 91, "name": "Ayush Badoni", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 92, "name": "Abhinav Manohar", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 93, "name": "Raj रजत Patidar", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 94, "name": "Shahrukh Khan", "role": "Batsman", "base_price": 50, "team": None},
    {"id": 95, "name": "Abdul Samad", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 96, "name": "Riyan Parag", "role": "Batsman", "base_price": 20, "team": None},
    {"id": 97, "name": "Harshal Patel", "role": "Bowler", "base_price": 100, "team": None},
    {"id": 98, "name": "Avesh Khan", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 99, "name": "Khaleel Ahmed", "role": "Bowler", "base_price": 50, "team": None},
    {"id": 100, "name": "Mukesh Kumar", "role": "Bowler", "base_price": 50, "team": None}
]

# 1. Sign-up Route
@app.route('/', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # Grab data from the HTML form
        username = request.form['username']
        password = request.form['password']
        
        if username and password:
            users[username] = password # Store user
            session['user'] = username # Log the user in via session
            return redirect(url_for('auction'))
            
    return render_template('signup.html')

# 2. Auction Dashboard Route
@app.route('/auction')
def auction():
    # If the user isn't logged in, send them back to sign up
    if 'user' not in session:
        return redirect(url_for('signup'))
        
    return render_template('auction.html', username=session['user'], players=players)

# 3. Handle Bidding Logic
@app.route('/bid/<int:player_id>', methods=['POST'])
def bid(player_id):
    if 'user' not in session:
        return redirect(url_for('signup'))
        
    try:
        bid_amount = int(request.form.get('bid_amount', 0))
    except ValueError:
        flash("Invalid bid amount entered.", "error")
        return redirect(url_for('auction'))
    
    # Check player data
    for player in players:
        if player['id'] == player_id:
            if player['team']:
                flash(f"{player['name']} is already sold!", "error")
            elif bid_amount < player['base_price']:
                flash(f"Bid for {player['name']} must be at least ₹{player['base_price']} Lakhs", "error")
            else:
                player['team'] = session['user']
                player['sold_price'] = bid_amount
                flash(f"Successfully bought {player['name']} for ₹{bid_amount} Lakhs!", "success")
            break
            
    return redirect(url_for('auction'))

# 4. Bought Players Route
@app.route('/bought')
def bought():
    if 'user' not in session:
        return redirect(url_for('signup'))
        
    # Filter the list to only include players who have a team assigned
    bought_players = [p for p in players if p['team'] is not None]
    
    return render_template('bought.html', username=session['user'], bought_players=bought_players)

# Required by Render/Gunicorn to serve the app
if __name__ == '__main__':
    app.run(debug=True)
