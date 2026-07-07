from flask import Flask, render_template, request

app = Flask(__name__)

songs = [
    {"id": 1, "title": "My Way", "artist": "Frank Sinatra"},
    {"id": 2, "title": "Yesterday", "artist": "The Beatles"},
    {"id": 3, "title": "Hotel California", "artist": "Eagles"},
    {"id": 4, "title": "Perfect", "artist": "Ed Sheeran"},
    {"id": 5, "title": "Hello", "artist": "Adele"}
]

queue = []

@app.route("/")
def home():
    search = request.args.get("search", "")

    results = []

    for song in songs:
        if search.lower() in song["title"].lower():
            results.append(song)

    return render_template(
        "index.html",
        results=results,
        queue=queue,
        search=search
    )

@app.route("/add/<int:song_id>", methods=["POST"])
def add(song_id):

    singer = request.form.get("singer")

    for song in songs:
        if song["id"] == song_id:
            queue.append({
                "singer": singer,
                "title": song["title"],
                "artist": song["artist"]
            })

    return "", 302, {"Location": "/"}


@app.route("/host")
def host():
    return render_template(
        "host.html",
        queue=queue
    )


@app.route("/next", methods=["POST"])
def next_song():

    if queue:
        queue.pop(0)

    return "", 302, {"Location": "/host"}


if __name__ == "__main__":
    app.run(debug=True)