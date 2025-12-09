from flask import Flask,render_template,request
import pickle
import numpy as np
from model import db,Patient
from flask_sqlalchemy import SQLAlchemy



# load the model 
with open('model/Heart disease prediction.pkl','rb') as file:
    model=pickle.load(file)
# now create the app 
app=Flask(__name__)
app.config.from_pyfile('instance/config.py')
db=SQLAlchemy(app)

# create function to get the form data from the page and add to the database
def add_patient(arr,prediction):
    sex='female' if arr[1]==0 else 'male'
    new_patient=Patient(age=arr[0],sex=sex,cp=arr[2],trestbps=arr[3],chol=arr[4],fbs=arr[5],restecg=arr[6],thalach=arr[7],exang=arr[8],oldpeak=arr[9],slope=arr[10],ca=arr[11],thal=arr[12],prediction=prediction)
    db.session.add(new_patient)
    db.session.commit()

# get the class 
def predict_class(predictions):
   pred_clas=''
   if predictions[0]==1:
       pred_clas='detect Heart Problem'
   else:
       pred_clas='No Disease Found '
   return pred_clas

# route the app
@app.route('/')
def home():
    return render_template('index.html')
# now route the prediction 
@app.route('/predict',methods=['POST'])
def predict():
  try:
    # get the columns values from page using request
    features=[[float(x) for x in request.form.values()]]
    # do the predictions 
    prediction=model.predict(features)
    # get the class 
    pred_clas=predict_class(prediction)
    # add to the database
    add_patient(np.array(features[0]),pred_clas)
    # return the result to the page 
    return render_template('submit.html',predicted_text=pred_clas)
  except Exception as ex:
      return render_template('index.html', predicted_text=f"Error: {str(ex)}")


if __name__ == "__main__":
    app.run(debug=True)