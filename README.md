# python-learning

## Run the FastAPI calculator

From the project directory, create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the development server:

```bash
uvicorn api:app --reload
```

The API listens at `http://127.0.0.1:8000`. Open `http://127.0.0.1:8000/docs` to explore its interactive documentation.

### Call it with curl

Run these commands in another terminal while the server is running:

```bash
curl "http://127.0.0.1:8000/health"
curl "http://127.0.0.1:8000/add?a=29&b=23"
curl "http://127.0.0.1:8000/subtract?a=10&b=18"
```

The math endpoints accept numeric `a` and `b` query parameters and return JSON, for example `{"result":52.0}`. Stop the server with `Ctrl+C`.
