#depuis l'image python
FROM python:3.12-slim
# le répertoire de travail
WORKDIR /app
# intégration des librairies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# intégration du fichier d'import des données
COPY import_csv.py .

CMD ["python", "import_csv.py", "/app/csv/healthcare_dataset.csv"]
