from flask import Flask, render_template, jsonify, request, json
from chat import get_response

app = Flask(__name__)

# Define a set of emojis representing different reactions
emojis = {
    "happy": "&#128522;",
    "neutral": "&#128528;",
    "sad": "&#128577;"
}

# Route to serve the HTML page
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_bot_response():
    user_message = request.form['user_message']

    # Check if the user's message is "thank you"
    if user_message.lower() == "thank you":
        response = "You're welcome! 😊 Please select an emoji that represents your how satisfied you are with bot suggestions" + \
                   "<button class='emoji-btn' onclick='sendFeedback(\"happy\")'>" + emojis["happy"] + "</button>" + \
                   "<button class='emoji-btn' onclick='sendFeedback(\"neutral\")'>" + emojis["neutral"] + "</button>" + \
                   "<button class='emoji-btn' onclick='sendFeedback(\"sad\")'>" + emojis["sad"] + "</button>"
    else:
        # Get response from the chatbot module
        response = get_response(user_message)

    return jsonify({'bot_response': response})

if __name__ == '__main__':
    app.run(debug=True)


# from flask import Flask, render_template, jsonify,request,json
# from chat import get_response

# app = Flask(__name__)

# # Route to serve the HTML page
# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/get_response', methods=['POST'])
# def get_bot_response():
#     user_message = request.form['user_message']
#     response = get_response(user_message)
#     return jsonify({'bot_response': response})


# if __name__ == '__main__':
#     app.run(debug=True)
# from flask import Flask, render_template, jsonify, request, json
# from chat import get_response

# app = Flask(__name__)

# # Route to serve the HTML page
# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/get_response', methods=['POST'])
# def get_bot_response():
#     user_message = request.form['user_message']
    
#     if user_message.lower() == "thank you":
#         response = "You're welcome! Would you mind providing feedback? Please rate your experience from 1 to 5."
#     else:
#         response = get_response(user_message)
        
#     return jsonify({'bot_response': response})

# if __name__ == '__main__':
#     app.run(debug=True)
