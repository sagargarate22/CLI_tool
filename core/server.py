from flask import Flask, make_response
import requests
import argparse

app = Flask(__name__)
cache = {}

@app.route('/')
@app.route('/<path:path>')
def proxy(path='/product'):
    if path in cache:
        res = make_response(cache[path])
        res.headers['x-Cache'] = "HIT"
    else:
        response = requests.get('https://dummyjson.com/products')
        cache[path] = response.text
        res = make_response(cache[path])
        res.headers['x-Cache'] = "MISS"
    return res


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=3000)
    parser.add_argument('--origin', type=str, default='http://dummyjson.com')
    args = parser.parse_args()

    app.run(port=args.port, debug=True)


if __name__ == '__main__':
    main()