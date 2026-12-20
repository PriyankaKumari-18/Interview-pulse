"""InterviewPulse Flask application."""
import json, os, secrets, uuid
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, jsonify, render_template, request, session
from dotenv import load_dotenv
from db import database, init_db
from evaluator import generate_questions, evaluate, offline_evaluate
from questions import BANKS, LEVELS

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def owner():
    if "owner" not in session: session["owner"] = str(uuid.uuid4())
    return session["owner"]

def public_interview(row):
    questions, results = json.loads(row["questions"]), json.loads(row["results"])
    return {"id": row["id"], "kind": row["kind"], "role": row["role"], "difficulty": row["difficulty"],
            "created_at": row["created_at"], "completed_at": row["completed_at"], "source": row["source"],
            "questions": [{"prompt": q["prompt"], "category": q["category"], "level": q["level"]} for q in questions],
            "results": results, "score":round(sum(r["score"] for r in results)/len(results)) if results else None}

def create_app(config=None):
    app = Flask(__name__, instance_path=str(ROOT / "instance"))
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    secret = os.getenv("SECRET_KEY")
    if not secret:
        secret_path = Path(app.instance_path) / "secret.key"
        if not secret_path.exists():
            try:
                with secret_path.open("x") as f: f.write(secrets.token_hex(32))
            except FileExistsError: pass
        secret = secret_path.read_text().strip()
    app.config.update(SECRET_KEY=secret, DB_ENGINE=os.getenv("DB_ENGINE","sqlite").lower(),
                      DB_PATH=str(Path(app.instance_path)/"interviewpulse.db"),
                      MAX_CONTENT_LENGTH=64*1024, SESSION_COOKIE_HTTPONLY=True,
                      SESSION_COOKIE_SAMESITE="Lax", SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE")=="1")
    if config: app.config.update(config)
    with app.app_context(): init_db()

    @app.get("/")
    def index():
        owner()
        return render_template("index.html")

    @app.get("/api/status")
    def status():
        return jsonify(ai_configured=bool(os.getenv("OPENAI_API_KEY")),
                       database=app.config["DB_ENGINE"], roles=list(BANKS), levels=LEVELS)

    @app.get("/api/interviews")
    def history():
        with database() as db:
            rows = db.query("SELECT * FROM interviews WHERE owner=? ORDER BY created_at DESC, id DESC", (owner(),))
        interviews = []
        for row in rows:
            item = public_interview(row)
            item["question_count"] = len(item.pop("questions"))
            item["answered_count"] = len(item.pop("results"))
            interviews.append(item)
        return jsonify(interviews=interviews)

    @app.post("/api/interviews")
    def start():
        data = request.get_json(silent=True)
        if not isinstance(data, dict): return jsonify(error="Please select valid interview settings."),400
        kind, role, difficulty, count = (data.get(k) for k in ("kind","role","difficulty","count"))
        if (kind not in ("Technical","HR","Mixed") or not isinstance(role,str) or role not in BANKS
                or difficulty not in LEVELS or type(count) is not int or count not in (3,5,8)):
            return jsonify(error="Please select valid interview settings."),400
        questions, source = generate_questions(kind, role, difficulty, count)
        item_id = str(uuid.uuid4())
        with database() as db:
            db.query("INSERT INTO interviews (id,owner,kind,role,difficulty,created_at,source,questions,results) VALUES (?,?,?,?,?,?,?,?,?)",
                     (item_id,owner(),kind,role,difficulty,now(),source,json.dumps(questions), "[]"))
            row = db.one("SELECT * FROM interviews WHERE id=?", (item_id,))
        return jsonify(public_interview(row)),201

    @app.get("/api/interviews/<item_id>")
    def detail(item_id):
        with database() as db: row=db.one("SELECT * FROM interviews WHERE id=? AND owner=?", (item_id,owner()))
        return (jsonify(public_interview(row)) if row else (jsonify(error="Interview not found."),404))

    @app.post("/api/interviews/<item_id>/answer")
    def submit(item_id):
        data = request.get_json(silent=True)
        if not isinstance(data,dict): return jsonify(error="Invalid answer."),400
        index, answer, skip = data.get("index"),data.get("answer"),data.get("skip") is True
        if type(index) is not int or index < 0 or not isinstance(answer,str) or len(answer)>6000:
            return jsonify(error="Invalid answer. Keep it within 6,000 characters."),400
        answer = "" if skip else answer.strip()
        if not skip and not answer: return jsonify(error="Write an answer or choose Skip."),400
        with database() as db:
            row = db.one("SELECT * FROM interviews WHERE id=? AND owner=?", (item_id,owner()))
        if not row: return jsonify(error="Interview not found."),404
        questions,results = json.loads(row["questions"]),json.loads(row["results"])
        if index < len(results): return jsonify(public_interview(row))
        if index != len(results) or index >= len(questions): return jsonify(error="This question is no longer active."),409
        outcome = offline_evaluate(questions[index],"") if skip else evaluate(questions[index],answer)
        outcome.update(answer=answer, skipped=skip, question=questions[index]["prompt"], category=questions[index]["category"])
        results.append(outcome)
        completed = now() if len(results)==len(questions) else None
        with database() as db:
            changed = db.query("UPDATE interviews SET results=?, completed_at=?, version=version+1 WHERE id=? AND owner=? AND version=?",
                              (json.dumps(results),completed,item_id,owner(),row["version"]))
            new_row = db.one("SELECT * FROM interviews WHERE id=? AND owner=?", (item_id,owner()))
        if not changed and len(json.loads(new_row["results"]))<=index: return jsonify(error="Please reload and try again."),409
        return jsonify(public_interview(new_row))

    @app.errorhandler(413)
    def too_large(_): return jsonify(error="Your answer is too large."),413

    return app

if __name__ == "__main__":
    create_app().run(host="127.0.0.1",port=int(os.getenv("PORT","5000")),debug=False)
