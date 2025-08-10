from mongoengine import Document, StringField, IntField, ListField, DateTimeField

class User(Document):
    Name = StringField(required=True)
    Email = StringField(required=True)
    Bedrooms = IntField(required=True)
    Bathrooms = IntField(required=True)
    Sqft_Living = IntField(required=True)
    Sqft_Lot = IntField(required=True)
    Floors = IntField(required=True)
    Waterfront = IntField(required=True)
    View = IntField(required=True)
    Condition = IntField(required=True)
    Yr_Built = IntField(required=True)
    Yr_Renovated = IntField(required=True)
    Prediction = IntField(required=True)
    Timestamp = DateTimeField(required=True)

    meta = {
        'collection': 'users',
        'db_alias': 'default',
    }