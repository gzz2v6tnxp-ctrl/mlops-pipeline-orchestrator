FROM python:3.10-slim

WORKDIR /app

RUN pip install scikit-learn joblib pandas numpy

COPY evaluate.py .

CMD ["python", "evaluate.py"]
