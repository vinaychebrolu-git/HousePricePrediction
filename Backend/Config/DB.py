from mongoengine import connect

def connect_db():
    connect(host='mongodb://localhost:27017/', db='HousePricePrediction', alias='default')

    print("Connected to MongoDB database 'HousePricePrediction' on localhost:27017🫡")