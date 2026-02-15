import os
from flask import Flask, render_template, request
import csv

app = Flask(__name__)


@app.route("/")
def home_page():
    return render_template("index.html")


@app.route("/<string:page_name>")
def pages(page_name):
    return render_template(page_name)

# ---


@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method == "POST":
        try:
            data = request.form.to_dict()
            # write_to_file(data)
            write_to_csv(data)
            return render_template("thankyou.html", data=data)
        except:
            return "Did not save to database"
    else:
        return "ERROR "


def write_to_file(data):
    with open("database.txt", mode="a") as database:
        email = data["email"]
        subject = data["subject"]
        message = data["message"]
        file = database.write(f"\n{email},{subject},{message}")


def write_to_csv(data):
    file_exists = os.path.isfile("database.csv")

    with open("database.csv", mode="a", newline="") as database2:
        email = data["email"]
        subject = data["subject"]
        message = data["message"]
        csv_writer = csv.writer(database2, delimiter=",",
                                quotechar="'", quoting=csv.QUOTE_MINIMAL)

        # Si el archivo no existe o está vacío, escribir los headers
        if not file_exists or os.path.getsize("database.csv") == 0:
            csv_writer.writerow(["Email", "Subject", "Message"])

        csv_writer.writerow([email, subject, message])


# -----------------------------------
# Variable global al inicio del archivo
# mi_variable = "xxxxxxxxxxxxxxxxx"


# @app.route("/")
# def home_page():
#     return render_template("index.html", mi_variable=mi_variable)


# @app.route("/index.html")
# def home_page_html():
#     return render_template("index.html", mi_variable=mi_variable)


# @app.route("/contact.html")
# def contact():
#     return render_template("contact.html")


# @app.route("/components.html")
# def components():
#     return render_template("components.html")


# @app.route("/work.html")
# def work():
#     return render_template("work.html")


# @app.route("/works.html")
# def works():
#     return render_template("works.html")


# @app.route("/about.html")
# def about():
#     return render_template("about.html")
