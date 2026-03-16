# Alpha & Omega — Christian Streaming Platform

> "I am the Alpha and the Omega, the First and the Last, the Beginning and the End." — Revelation 22:13

A video-sharing and streaming platform dedicated to Christ-centred content: sermons, worship sessions, Bible studies, testimonies, kids content, and mission reports.

---

## Features

| Feature | Details |
|---|---|
| **Hero Carousel** | Auto-advancing featured video slider with touch/keyboard support |
| **Video Player** | HTML5 player with poster thumbnail and full controls |
| **6 Categories** | Sermons, Worship, Bible Study, Testimonies, Kids & Family, Missions |
| **Search** | Full-text search across titles, descriptions, and tags |
| **Upload Form** | Drag-and-drop video upload with guidelines and progress indicator |
| **Channel Profiles** | Subscriber counts, avatars, and descriptions |
| **Responsive Design** | Mobile-first, works on all screen sizes |
| **Dark Theme** | Deep purple & gold branding system |
| **REST API** | `/api/videos` and `/api/search` JSON endpoints |

## Tech Stack

- **Backend:** Python · Flask
- **Frontend:** Vanilla HTML5 / CSS3 / JavaScript (no framework required)
- **Fonts:** Cinzel (brand) · Inter (body) via Google Fonts
- **Icons:** Font Awesome 6

## Quick Start

```bash
cd alpha-omega
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:5050` in your browser.

## Project Structure

```
alpha-omega/
├── app.py              # Flask app — routes, mock data
├── requirements.txt
├── static/
│   ├── css/style.css   # Design system (Purple · Gold · Dark)
│   └── js/app.js       # Hero slider, upload, toasts, etc.
└── templates/
    ├── base.html        # Navbar, footer, shared layout
    ├── index.html       # Home — hero + categories + recent videos
    ├── video.html       # Video player page + related sidebar
    ├── category.html    # Category browse page
    ├── search.html      # Search results
    └── upload.html      # Upload / publish form
```

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/videos` | All videos (optional `?category=sermons`) |
| `GET` | `/api/search?q=grace` | Search videos by keyword |

---

Built with love for the Kingdom. To God be the glory.
