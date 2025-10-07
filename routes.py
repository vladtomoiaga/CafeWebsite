from db import db, Cafe
from flask import Blueprint, redirect, url_for, render_template, request
from forms import CafeForm

routes = Blueprint("routes", __name__)

@routes.route("/")
def home():
    """This method create the route the Home page"""
    result = db.session.execute(db.select(Cafe).order_by(Cafe.name))
    all_cafes = result.scalars().all()
    cafes_list = [cafe.to_dict() for cafe in all_cafes]
    return render_template("index.html",
                           cafes=cafes_list)


@routes.route("/get_cafe_by_name")
def get_cafe_by_name():
    """This method create the route the Home page"""
    query_name = request.args.get("name")
    result = db.session.execute(db.select(Cafe).where(Cafe.name == query_name))
    cafe = result.scalars().all()
    cafes_list = [cafe.to_dict() for cafe in cafe]

    if cafe:
        return render_template("index.html",
                               cafes=cafes_list)
    else:
        cafe_name_not_found_message = f"Cafe {query_name} was not found."
        return redirect(url_for("routes.home",
                                message=cafe_name_not_found_message))


@routes.route("/get_cafe_by_loc")
def get_cafe_by_loc():
    query_location = request.args.get("location")
    result = db.session.execute(db.select(Cafe).where(Cafe.location == query_location))
    all_cafes_location = result.scalars().all()
    cafes_list = [cafe.to_dict() for cafe in all_cafes_location]

    if all_cafes_location:
        return render_template("index.html",
                               cafes=cafes_list)
    else:
        loc_not_found_message = f"Location {query_location} was not found."
        return redirect(url_for("routes.home",
                                message=loc_not_found_message))

@routes.route("/get_cafe_by_toilet")
def get_cafe_by_toilet():
    query_toilet = request.form.getlist("toilet")
    print(query_toilet)
    result = db.session.execute(db.select(Cafe).where(Cafe.has_toilet == query_toilet))
    all_cafes_toilet = result.scalars().all()
    cafes_list = [cafe.to_dict() for cafe in all_cafes_toilet]

    if all_cafes_toilet:
        return render_template("index.html",
                               cafes=cafes_list)
    else:
        loc_not_found_message = f"Location {query_toilet} was not found."
        return redirect(url_for("routes.home",
                                message=loc_not_found_message))

@routes.route("/post_new_cafe", methods=["GET", "POST"])
def post_new_cafe():
    """This method create the route, when the user want to create a new cafe place"""
    cafe_form = CafeForm()

    # if cafe_form.delete.data:
    #     return redirect(url_for("post_new_cafe"))

    if cafe_form.validate_on_submit():
        new_cafe = Cafe(
            name=cafe_form.name.data,
            map_url=cafe_form.map_url.data,
            img_url=cafe_form.img_url.data,
            location=cafe_form.location.data,
            has_sockets=cafe_form.sockets.data,
            has_toilet=cafe_form.toilet.data,
            has_wifi=cafe_form.wifi.data,
            can_take_calls=cafe_form.calls.data,
            seats=cafe_form.seats.data,
            coffee_price=cafe_form.coffee_price.data,
        )

        # Verify if the name in the db
        name_in_db = db.session.execute(db.select(Cafe).where(Cafe.name == cafe_form.name.data)).scalar()

        # Verify the name exists
        if name_in_db:
            name_message = f"{new_cafe.name} exists. Please change the name."
            return redirect(
                url_for("routes.post_new_cafe",
                        message=name_message,
                        mode="add",
                        form_action=url_for("routes.post_new_cafe")))
        else:
            db.session.add(new_cafe)
            db.session.commit()
            add_new_cafe_message = f"{new_cafe.name} was added."

        return redirect(url_for("routes.post_new_cafe",
                                message=add_new_cafe_message,
                                mode="add",
                                form_action=url_for("routes.post_new_cafe")))

    return render_template("add_edit_cafe.html",
                           mode="add",
                           form=cafe_form,
                           form_action=url_for("routes.post_new_cafe"))


# Updating the price of a cafe based on a particular id
@routes.route("/update-cafe/<int:cafe_id>", methods=["POST", "PATCH"])
def update_cafe(cafe_id):
    """This method create the route, when the user want to update a cafe place"""
    cafe_to_edit = db.session.get(Cafe, cafe_id)

    # Populate all the field with the data from DB
    cafe_form = CafeForm(obj=cafe_to_edit)

    if cafe_form.validate_on_submit():
        cafe_to_edit.name = cafe_form.name.data
        cafe_to_edit.map_url = cafe_form.map_url.data
        cafe_to_edit.img_url = cafe_form.img_url.data
        cafe_to_edit.location = cafe_form.location.data
        cafe_to_edit.has_sockets = cafe_form.sockets.data
        cafe_to_edit.has_toilet = cafe_form.toilet.data
        cafe_to_edit.has_wifi = cafe_form.wifi.data
        cafe_to_edit.can_take_calls = cafe_form.calls.data
        cafe_to_edit.seats = cafe_form.seats.data
        cafe_to_edit.coffee_price = cafe_form.coffee_price.data

        # Verify name in DB, but excludes the current name
        name_in_db = db.session.execute(db.select(Cafe).where(Cafe.name == cafe_form.name.data, Cafe.id != cafe_to_edit.id)).scalar()

        if name_in_db:
            name_message = f"{cafe_form.name.data} exists. Please change the name."
            return redirect(url_for("routes.update_cafe",
                                    cafe_id=cafe_to_edit.id,
                                    message=name_message,
                                    mode="edit"))
        else:
            db.session.commit()
            return redirect(url_for("routes.home"))
    else:
        return render_template("add_edit_cafe.html",
                               mode="edit",
                               form=cafe_form,
                               cafe=cafe_to_edit,
                               form_action=url_for("routes.update_cafe",
                                                   cafe_id=cafe_to_edit.id,
                                                   mode="edit"))


# Deletes a cafe with a particular id
@routes.route("/delete/<int:cafe_id>", methods=["POST"])
def delete_cafe(cafe_id):
    """This method create the route, when the user want to delete a cafe place"""
    try:
        cafe = db.session.get(Cafe, cafe_id)
    except AttributeError:
        delete_cafe_message = "Sorry that cafe was not found in the database."
        return redirect(url_for("routes.home",
                                message=delete_cafe_message))
    else:
        db.session.delete(cafe)
        db.session.commit()
        delete_cafe_message = f"{cafe.name} was deleted."
        return redirect(url_for("routes.home",
                                message=delete_cafe_message))
