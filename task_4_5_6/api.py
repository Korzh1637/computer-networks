import subprocess
import sys
import csv

from flask import Flask, request, jsonify

from db import Database


app = Flask(__name__)

@app.route('/parse')
def parse():
    url = request.args.get('url')
    subprocess.run([sys.executable, "/myapp/parser.py", "--url", url], check=True)
    
    quotes = []
    with open("quotes.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row:
                quotes.append(row)
    
    with Database() as db:
        count = db.save_quotes(quotes)
    return jsonify({"status": "ok", "saved": count})


@app.route('/data')
def get_data():
    with Database() as db:
        quotes = db.get_all_quotes()
    return jsonify(quotes)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)