from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>學號：41443104</h1><p>網際網路作業上架成功！</p>"