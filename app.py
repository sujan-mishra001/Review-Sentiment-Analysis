from flask import Flask,render_template,request,jsonify
import os
import pickle

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(BASE_DIR, "Trained_data.pkl")

with open(filename, "rb") as file:
    model = pickle.load(file)

app=Flask(__name__)

def get_reaction(text):
    pred=model.predict([text])[0]
    if str(pred.lower()) == 'happy':
        return "😊 Positive review!"
    else:
        return " 😞 Negative review!"
    
@app.route('/',methods=['GET','POST'])
def index():
 
    reaction = None

    if request.method=='POST':
        review=request.form.get('review')
        if review:
            reaction=get_reaction(review.strip())

    return render_template('index.html',reaction=reaction)
   
if __name__ =='__main__':
    app.run(debug=True,host='0.0.0.0')