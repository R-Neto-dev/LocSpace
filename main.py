from flask import Flask
import json 
import os

app = Flask(__name__)
app.secret_key = "REGIS_NETO"

os.makedirs("static/imagens", exist_ok=True)

from auth import *
from espaco import *

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)