from flask import Flask, send_from_directory, jsonify, request
import os

app = Flask(__name__, static_folder='.', static_url_path='')

@app.after_request
def cache_vendor(response):
    # vendor/ 下是带版本路径的第三方库，内容不变，允许浏览器与 Cloudflare
    # 边缘长期缓存；默认的 no-cache 会让 CF 把每个库文件都当动态请求回源
    if request.path.startswith('/vendor/'):
        response.headers['Cache-Control'] = 'public, max-age=31536000, immutable'
    return response

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def static_file(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8086, debug=False)