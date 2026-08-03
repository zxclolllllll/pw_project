from flask import Flask, render_template, request
import csv

app = Flask(__name__)



    





@app.route("/")
def home():
    return render_template("index.html")


@app.route("/new_note", methods=["GET", "POST"])
def new_note():
    if request.method == "POST":
        date = request.form.get("date")
        venue = request.form.get("venue")
        notes = request.form.get("notes")
        actions = request.form.get("actions")
        #file closes after with block
        with open("NOTES.csv", "w") as file:
            writer = csv.writer(file)
            writer.writerow([date, venue, notes, actions])
    return render_template("new_note.html")
    


@app.route("/notes")
def notes():
    #return render_template("notes.html")#, entries=entries
    with open("NOTES.csv", "r") as file:
        reader = csv.reader(file)
        data = reader.readrows()
        return data

@app.route("/weather")
def weather():
    return render_template("weather.html")#, data=data


if __name__ == "__main__":
    app.run()
