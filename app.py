from flask import Flask, render_template, jsonify
import requests
import xml.etree.ElementTree as ET

app = Flask(__name__)

FEED_URL = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"

def fetch_release_notes():
    try:
        resp = requests.get(FEED_URL, timeout=10)
        resp.raise_for_status()
    except Exception:
        return []
    root = ET.fromstring(resp.content)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    notes = []
    for entry in root.findall('atom:entry', ns):
        title = entry.find('atom:title', ns).text or ""
        link_elem = entry.find('atom:link', ns)
        link = link_elem.attrib.get('href') if link_elem is not None else ""
        updated = entry.find('atom:updated', ns).text or ""
        summary = entry.find('atom:summary', ns).text or ""
        notes.append({
            "title": title,
            "link": link,
            "updated": updated,
            "summary": summary,
        })
    return notes

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/notes')
def api_notes():
    return jsonify(fetch_release_notes())

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
