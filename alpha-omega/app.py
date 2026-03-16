"""
Alpha & Omega Video Platform
A Christian streaming platform for sermons, worship, Bible studies, and more.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os

app = Flask(__name__)

# ─── Mock Data ──────────────────────────────────────────────────────────────

CATEGORIES = [
    {"id": "sermons",     "name": "Sermons",       "icon": "fa-church",       "color": "#7B2D8B"},
    {"id": "worship",     "name": "Worship",        "icon": "fa-music",        "color": "#C9A84C"},
    {"id": "bible-study", "name": "Bible Study",    "icon": "fa-book-bible",   "color": "#2D5A8B"},
    {"id": "testimony",   "name": "Testimonies",    "icon": "fa-hands-praying","color": "#2D8B5A"},
    {"id": "kids",        "name": "Kids & Family",  "icon": "fa-children",     "color": "#E05A2B"},
    {"id": "missions",    "name": "Missions",       "icon": "fa-globe",        "color": "#8B2D2D"},
]

VIDEOS = [
    {
        "id": "1",
        "title": "The Grace That Saves — Sunday Sermon",
        "description": "Pastor James opens Scripture to reveal the transforming power of God's grace and how it covers every sin. A powerful message rooted in Ephesians 2:8-9.",
        "category": "sermons",
        "channel": "Grace Fellowship Church",
        "channel_id": "grace-fellowship",
        "thumbnail": "https://picsum.photos/seed/sermon1/640/360",
        "duration": "48:22",
        "views": "12,450",
        "date": "March 10, 2026",
        "featured": True,
        "tags": ["grace", "salvation", "ephesians"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "2",
        "title": "Oceans — Live Worship Night",
        "description": "Join us for a spirit-filled evening of praise and worship. Our worship team leads the congregation in songs that exalt the name of Jesus.",
        "category": "worship",
        "channel": "Zion Worship Collective",
        "channel_id": "zion-worship",
        "thumbnail": "https://picsum.photos/seed/worship1/640/360",
        "duration": "1:02:15",
        "views": "34,200",
        "date": "March 8, 2026",
        "featured": True,
        "tags": ["worship", "praise", "live"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "3",
        "title": "Revelation Study — The Seven Churches",
        "description": "An in-depth verse-by-verse journey through Revelation chapters 2 and 3. Understand the prophetic messages to the seven churches and their relevance today.",
        "category": "bible-study",
        "channel": "Deep Roots Ministry",
        "channel_id": "deep-roots",
        "thumbnail": "https://picsum.photos/seed/bible1/640/360",
        "duration": "55:40",
        "views": "8,770",
        "date": "March 5, 2026",
        "featured": False,
        "tags": ["revelation", "prophecy", "bible study"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "4",
        "title": "From Addiction to Redemption — My Testimony",
        "description": "Marcus shares his powerful story of how Jesus delivered him from a decade of addiction and restored his family. A testimony of hope and transformation.",
        "category": "testimony",
        "channel": "Set Free Stories",
        "channel_id": "set-free",
        "thumbnail": "https://picsum.photos/seed/testimony1/640/360",
        "duration": "28:05",
        "views": "21,300",
        "date": "March 2, 2026",
        "featured": True,
        "tags": ["testimony", "addiction", "redemption"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "5",
        "title": "VBS Songs: Jesus Loves Me (Kids Edition)",
        "description": "Fun, animated Bible songs for children ages 3-10. Teach your little ones the love of Jesus through music and colorful storytelling.",
        "category": "kids",
        "channel": "Little Lambs TV",
        "channel_id": "little-lambs",
        "thumbnail": "https://picsum.photos/seed/kids1/640/360",
        "duration": "22:10",
        "views": "45,600",
        "date": "February 28, 2026",
        "featured": False,
        "tags": ["kids", "children", "songs"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "6",
        "title": "Reaching the Nations — Mission Report Africa 2026",
        "description": "Follow our missionaries as they bring the Gospel to remote villages in East Africa. Incredible stories of faith, healing, and church planting.",
        "category": "missions",
        "channel": "Go & Make Ministries",
        "channel_id": "go-and-make",
        "thumbnail": "https://picsum.photos/seed/missions1/640/360",
        "duration": "37:55",
        "views": "6,890",
        "date": "February 25, 2026",
        "featured": False,
        "tags": ["missions", "africa", "evangelism"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "7",
        "title": "The Armor of God — Wednesday Bible Study",
        "description": "Pastor Sarah unpacks Ephesians 6:10-18, breaking down each piece of spiritual armor and teaching how to stand firm in spiritual warfare.",
        "category": "bible-study",
        "channel": "Grace Fellowship Church",
        "channel_id": "grace-fellowship",
        "thumbnail": "https://picsum.photos/seed/bible2/640/360",
        "duration": "44:30",
        "views": "9,120",
        "date": "February 20, 2026",
        "featured": False,
        "tags": ["ephesians", "spiritual warfare", "armor of god"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
    {
        "id": "8",
        "title": "Holy Spirit Come — Spontaneous Worship",
        "description": "An unscripted, Spirit-led worship session where our team follows the leading of the Holy Spirit. Recorded live at our weekly prayer meeting.",
        "category": "worship",
        "channel": "Zion Worship Collective",
        "channel_id": "zion-worship",
        "thumbnail": "https://picsum.photos/seed/worship2/640/360",
        "duration": "1:18:42",
        "views": "18,950",
        "date": "February 18, 2026",
        "featured": False,
        "tags": ["worship", "holy spirit", "spontaneous"],
        "video_url": "https://www.w3schools.com/html/mov_bbb.mp4",
    },
]

CHANNELS = {
    "grace-fellowship": {
        "id": "grace-fellowship",
        "name": "Grace Fellowship Church",
        "description": "A Spirit-filled community committed to preaching the uncompromised Word of God.",
        "subscribers": "24,800",
        "avatar": "https://picsum.photos/seed/channel1/100/100",
    },
    "zion-worship": {
        "id": "zion-worship",
        "name": "Zion Worship Collective",
        "description": "Crafting songs and moments that usher people into the presence of God.",
        "subscribers": "61,200",
        "avatar": "https://picsum.photos/seed/channel2/100/100",
    },
    "deep-roots": {
        "id": "deep-roots",
        "name": "Deep Roots Ministry",
        "description": "Verse-by-verse Bible teaching for growing disciples.",
        "subscribers": "15,400",
        "avatar": "https://picsum.photos/seed/channel3/100/100",
    },
}

# ─── Routes ──────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    featured = [v for v in VIDEOS if v.get("featured")]
    recent   = sorted(VIDEOS, key=lambda v: v["date"], reverse=True)[:6]
    return render_template("index.html",
                           featured=featured,
                           recent=recent,
                           categories=CATEGORIES)


@app.route("/video/<video_id>")
def video(video_id):
    vid = next((v for v in VIDEOS if v["id"] == video_id), None)
    if not vid:
        return redirect(url_for("index"))
    related = [v for v in VIDEOS if v["category"] == vid["category"] and v["id"] != video_id][:4]
    channel = CHANNELS.get(vid["channel_id"])
    return render_template("video.html",
                           video=vid,
                           related=related,
                           channel=channel,
                           categories=CATEGORIES)


@app.route("/category/<cat_id>")
def category(cat_id):
    cat  = next((c for c in CATEGORIES if c["id"] == cat_id), None)
    if not cat:
        return redirect(url_for("index"))
    vids = [v for v in VIDEOS if v["category"] == cat_id]
    return render_template("category.html",
                           category=cat,
                           videos=vids,
                           categories=CATEGORIES)


@app.route("/search")
def search():
    q    = request.args.get("q", "").lower()
    results = []
    if q:
        results = [
            v for v in VIDEOS
            if q in v["title"].lower()
            or q in v["description"].lower()
            or any(q in tag for tag in v["tags"])
        ]
    return render_template("search.html",
                           query=request.args.get("q", ""),
                           results=results,
                           categories=CATEGORIES)


@app.route("/upload")
def upload():
    return render_template("upload.html", categories=CATEGORIES)


@app.route("/api/videos")
def api_videos():
    cat = request.args.get("category")
    data = [v for v in VIDEOS if v["category"] == cat] if cat else VIDEOS
    return jsonify(data)


@app.route("/api/search")
def api_search():
    q = request.args.get("q", "").lower()
    results = [
        v for v in VIDEOS
        if q in v["title"].lower() or any(q in t for t in v["tags"])
    ] if q else []
    return jsonify(results)


# ─── Entry Point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, port=5050)
