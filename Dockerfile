FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

COPY . .

RUN apt-get update && apt-get install -y nodejs npm
RUN npm install
RUN npm run build

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]