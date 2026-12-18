# User Profile Card Generator

A responsive one-page profile card generator using Flask, HTML, CSS, JavaScript Fetch API, and server-side validation.

## Features
- Name, bio, and image URL form fields.
- Sends JSON to `POST /profile` using `fetch()`.
- Server validates required fields, bio length (maximum 300 characters), and HTTPS image URL.
- Returns JSON; the page builds the card from the server response without reloading.
- Uses DOM `textContent` for user text, so `<b>hi</b>` appears literally and is not interpreted as HTML.
- Invalid submissions return HTTP 400 with clear field messages.

## Setup and run

Requires Python 3.9+.

```bash
python -m venv venv
```

Windows PowerShell:
```powershell
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install and run:
```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## API

`POST /profile` request:
```json
{
  "name": "Alex Morgan",
  "bio": "Developer who enjoys building useful things.",
  "image_url": "https://example.com/profile.jpg"
}
```

Success returns HTTP 201 with `{ "message": "...", "profile": { ... } }`.
Invalid data returns HTTP 400 with an `error` and `fields` object.

## Screenshots

- `screenshots/valid-submission.png` — example of a valid profile submission and generated card.
- `screenshots/invalid-submission.png` — example validation errors for invalid fields.

## Verify the requirements

1. Submit blank fields or an image URL beginning with `http://`: the server responds with HTTP 400 and a message.
2. Enter `<b>hi</b>` as the bio: it appears literally in the card because JavaScript uses `textContent`, not `innerHTML`.
3. The card is created from `data.profile`, the JSON returned by Flask.

## Publish as a public GitHub repository

Create a public repository named `user-profile-card-generator`, then run these commands in this folder:

```bash
git init
git add .
git commit -m "Build Flask user profile card generator"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/user-profile-card-generator.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Do not commit the `venv/` folder.
