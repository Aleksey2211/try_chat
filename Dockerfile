FROM python:3.11-slim

WORKDIR /checkapp

# Сначала копируем requirements.txt для кэширования
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Затем копируем остальные файлы
COPY . .

#CMD ["python", "main.py"]
CMD ["uvicorn", "main:check_app", "--host", "0.0.0.0", "--port", "8000"]