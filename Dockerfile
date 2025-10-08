FROM python:3.11-slim

WORKDIR /project

COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . .

# PYTHONPATH указывает на корень проекта
ENV PYTHONPATH="/project/app"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]