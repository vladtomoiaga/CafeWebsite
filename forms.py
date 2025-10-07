from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, BooleanField
from wtforms.validators import Length, URL

# Create a CafeForm
class CafeForm(FlaskForm):
    name = StringField(label="Name", validators=[Length(min=2, max=250, message="Field must be at least 2 characters and maximum of 250 characters long.")])
    map_url = StringField(label="Map", validators=[URL()])
    img_url = StringField(label="Image", validators=[URL()])
    location = StringField(label="Location", validators=[Length(min=2, max=250, message="Field must be at least 2 characters and maximum of 250 characters long.")])
    seats = StringField(label="Seats", validators=[Length(min=1, max=250, message="Field must be at least 1 character and maximum of 250 characters long.")])
    toilet = BooleanField(label="Toilet") # checkbox
    wifi = BooleanField(label="Wifi")
    sockets = BooleanField(label="Sockets")
    calls = BooleanField(label="Calls")
    coffee_price = StringField(label="Coffee price", validators=[Length(min=1, max=250, message="Field must be at least 1 character and maximum of 250 characters long.")])
    add = SubmitField(label="Add Cafe")
    edit = SubmitField(label="Edit Cafe")
    delete = SubmitField(label="Clear")
