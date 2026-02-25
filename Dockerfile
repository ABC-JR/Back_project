FROM python:3.11-slim

COPY . .

RUN pip install -r requirments.txt

CMD["uvicorn" , "main:app"]
