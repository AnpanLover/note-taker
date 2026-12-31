![demo_gif](demo/demo.gif)

# Note Taker

A browser-based note taking application, that you can write and save your message!
i made this for practice FastAPI web framework

**Status:** Finished (2026-11-14 to 2026-12-30)

**Type:** Practice

**Tech:** Python, FastAPI, HTML CSS Javascript + Oat CSS, SQLite

## Screenshots
<div>
    <img src="demo/homepage.png" width="49%">
    <img src="demo/homepage_2.png" width="49%">
    <img src="demo/edit_note.png" width="49%">
</div>


## What it does

- You can save your message as note!
- You can set status for your note! (Pin and Archive)
- You can filtering note based on note's status!

## What I learned

- using FastAPI to process and send data
- REST API to communicate between frontend and backend
- using Classless CSS to make fast good-looking web page
- learn to organize the project folder so it easy to work with
- strengthen my coding skill
- working with sqlite database to store persistent data

## How to Run

### Setup

#### install dependencies

Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Running

Linux
```bash
source venv/bin/activate
fastapi run app/main.py --port 8000
```

and go to **localhost:8000** in your browser and it done!

## Credits

**"FastAPI Interactive"** for learning FastAPI
[FastAPI Interactive Doc](https://www.fastapiinteractive.com/)

**"Oat CSS"** for classless css
[Oat CSS Doc](https://oat.ink/)

**"Google Icon"** for free icons
