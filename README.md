# Project 4 Setup - APP DEVELOPMENT ADVANCED

## Setting up the project

Set up python

```bash
python3 -m venv .venv # (or `uv venv --python python3.12 --seed` if using uv)
source .venv/bin/activate
pip install -r requirements.txt
```

Copy .env.example as .env and replace variables

```bash
cp .env.example .env
# Open .env in Editor
```

## Using testclient

Health query

```bash
$ python client.py
200
{'status': 'ok'}
```

Valid question

```bash
$ python client.py question "How are you?"
200
{'answer': 'Stub response to: How are you?'}
```

Wrong question parameter name

```bash
$ python client.py myquestion "How are you?"
422
{'detail': [{'type': 'missing', 'loc': ['body', 'question'], 'msg': 'Field required', 'input': {'myquestion': 'How are you?'}}]}
```
