from flask import Flask, render_template, request
import math

app = Flask(__name__)

# размеры контейнера 40HC (мм)
container_length = 12032
container_width = 2350
container_height = 2690


@app.route("/", methods=["GET", "POST"])
def index():

    result = None

    if request.method == "POST":

        box_length = int(request.form["length"])
        box_width = int(request.form["width"])
        box_height = int(request.form["height"])
        total_boxes = int(request.form["quantity"])

        boxes_l = container_length // box_length
        boxes_w = container_width // box_width
        boxes_h = container_height // box_height

        max_boxes = boxes_l * boxes_w * boxes_h

        containers_needed = math.ceil(total_boxes / max_boxes)

        result = {
            "max_boxes": max_boxes,
            "containers": containers_needed
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)