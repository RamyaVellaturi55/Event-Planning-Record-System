from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage
events = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create_event():

    if request.method == "POST":
        event_type = request.form["event_type"]
        event_name = request.form["event_name"]
        event_date = request.form["event_date"]
        event_time = request.form["event_time"]
        location = request.form["location"]

        # ❌ Block same DATE booking
        for e in events:
            if e["date"] == event_date:
                return "❌ This date is already booked. Choose another date."

        events.append({
            "type": event_type,
            "name": event_name,
            "date": event_date,
            "time": event_time,
            "location": location
        })

        return redirect(url_for("view_events"))

    return render_template("create_event.html", events=events)

@app.route("/view")
def view_events():
    return render_template("view_events.html", events=events)
@app.route("/update/<int:index>", methods=["GET", "POST"])
def update_event(index):

    if request.method == "POST":
        events[index]["type"] = request.form["event_type"]
        events[index]["name"] = request.form["event_name"]
        events[index]["date"] = request.form["event_date"]
        events[index]["time"] = request.form["event_time"]
        events[index]["location"] = request.form["location"]

        return redirect(url_for("view_events"))

    return render_template("update_event.html", event=events[index], index=index)

@app.route("/delete/<int:index>")
def delete_event(index):
    events.pop(index)
    return redirect(url_for("view_events"))

if __name__ == "__main__":
    app.run(debug=True)
