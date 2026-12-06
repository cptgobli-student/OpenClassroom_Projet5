import csv
import os
import sys
import configparser

from datetime import datetime
from pymongo import MongoClient
from bson import ObjectId




#definition de fonction de conversion de format de date
def parse_date(value):
    return datetime.strptime(value.strip(), "%Y-%m-%d")

# lecture du CSV et construction des des collection   
def read_csv_data(filepath):    
# tableaux des patients,admissions,administrations
    patients=[]
    admissions=[]
    administrations = []
    administration_ids = {}

# ouverture du ficher 
    with open(fichier, newline="", encoding="utf-8-sig") as file:
        # lecture
        reader = csv.DictReader(file,delimiter=";")
    
    # pour chaque ligne construction du document d'admission
        for row in reader:
            patient_id = ObjectId()
            admission_id = ObjectId()
            administration_id = ObjectId()
        
            cle = (
                row["Medical Condition"].strip(),
                row["Medication"].strip(),
                row["Test Results"].strip(),
            )
        
            if cle not in administration_ids:
                administration_id= ObjectId()
                administration_ids[cle] = administration_id
                administrations.append({
                    "_id": administration_id,
                    "condition_medicale": cle[0],
                    "medication": cle[1],
                    "resultats": cle[2],
                })
            else:
                administration_id = administration_ids[cle]
        

            patient = {
                "_id": patient_id,
                "nom": row["Name"].strip(),
                "age": int(row["Age"]),
                "genre": row["Gender"].strip(),
                "groupe_sanguin": row["Blood Type"].strip(),
            }
            # L'_id sera généré par MongoDB à l'insertion.
            patients.append(patient)
            admission_id = ObjectId()
            admissions.append({
                "_id": admission_id,
                "patient_id":patient_id,
                "administration_id": administration_id,
                "date_admission": parse_date(row["Date of Admission"]),
                "medecin": row["Doctor"].strip(),
                "hospital": row["Hospital"].strip(),
                "assureur": row["Insurance Provider"].strip(),
                "montant_facture": float(row["Billing Amount"]),
                "num_chambre": int(row["Room Number"]),
                "type_admission": row["Admission Type"].strip(),
                "date_sortie": parse_date(row["Discharge Date"]),
           
            })
        return patients, admissions, administrations

#insertion des données par collections : patients, admissions, administrations
def insert_data(mongo_uri, patients, admissions, administrations):
        
# si les documents existent
    if patients:
    # client PyMongo, connecté à la base
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        try:
            client.admin.command("ping")  # Vérifie la connexion
            db = client["hospitalDB"]
            # insertion de l'ensemble des documents
            patient_result = db["patients"].insert_many(patients)
            administration_result = db["administrations"].insert_many(administrations)
            admission_result = db["admissions"].insert_many(admissions)
            print(
                f"{len(patients)} patients, "
                f"{len(admissions)} admissions et "
                f"{len(administrations)} administrations importés."
            )
        finally:
            client.close()
    else:
        print("Aucune ligne à importer.")

# Appel aux fonctions
if __name__ == "__main__":
    
    config = configparser.ConfigParser()
    config.read("dns.ini")
    MONGO_ROOT_USER =config["dns"]["MONGO_ROOT_USER"]
    MONGO_ROOT_PASSWORD=config["dns"]["MONGO_ROOT_PASSWORD"]
    hostname = config["dns"]["hostname"]
    port =config["dns"]["port"]
    fichier = sys.argv[1] if len(sys.argv) > 1 else "./data/healthcare_dataset.csv"
    MONGO_URI=os.getenv("MONGO_URI",f"mongodb://{MONGO_ROOT_USER}:{MONGO_ROOT_PASSWORD}@{hostname}:{port}/?authSource=admin")
    patients, admissions, administrations = read_csv_data(fichier)
    insert_data(MONGO_URI, patients, admissions, administrations)
