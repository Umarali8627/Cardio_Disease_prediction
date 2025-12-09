from flask_sqlalchemy import SQLAlchemy
# now create the db object
db = SQLAlchemy()
# create a class for the table
class Patient(db.Model):    
    __tablename__  = 'Patient'
    id = db.Column(db.Integer, primary_key=True)
    age=db.Column(db.Integer)
    sex=db.Column(db.String(10))
    cp=db.Column(db.Integer)
    trestbps=db.Column(db.Integer)  
    chol=db.Column(db.Integer)
    fbs=db.Column(db.Integer)
    restecg=db.Column(db.Integer)
    thalach=db.Column(db.Integer)
    exang=db.Column(db.Integer) 
    oldpeak=db.Column(db.Float)
    slope=db.Column(db.Integer)
    ca=db.Column(db.Integer)
    thal=db.Column(db.Integer)
    prediction=db.Column(db.String(20))

    # create the constructor
    def __init__(self,age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,prediction):
        self.age=age
        self.sex=sex
        self.cp=cp
        self.trestbps=trestbps
        self.chol=chol
        self.fbs=fbs
        self.restecg=restecg
        self.thalach=thalach
        self.exang=exang
        self.oldpeak=oldpeak
        self.slope=slope
        self.ca=ca
        self.thal=thal
        self.prediction=prediction
    def __repr__(self):
        return f'<Patient {self.age} {self.sex} {self.cp} {self.trestbps} {self.chol} {self.fbs} {self.restecg} {self.thalach} {self.exang} {self.oldpeak} {self.slope} {self.ca} {self.thal} {self.prediction}>'
