FROM python:3.11

WORKDIR /main

COPY requirements.txt .

RUN apt update && apt install -y ffmpeg && apt clean

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
