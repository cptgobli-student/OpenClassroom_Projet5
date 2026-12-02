from pymongo import MongoClient
import os
import configparser
config = configparser.ConfigParser()
config.read("dns.ini")
MONGO_ROOT_USER =config["dns"]["MONGO_ROOT_USER"]
MONGO_ROOT_PASSWORD=config["dns"]["MONGO_ROOT_PASSWORD"]
hostname = config["dns"]["hostname"]
port =config["dns"]["port"]

#fichier = sys.argv[1] if len(sys.argv) > 1 else "./data/healthcare_dataset.csv"

# connexion
#MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
#si base back
MONGO_URI=os.getenv("MONGO_URI",f"mongodb://{MONGO_ROOT_USER}:{MONGO_ROOT_PASSWORD}@{hostname}:{port}/?authSource=admin")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
collection = client["hospitalDB"]["patients"]

resultat = collection.update_many(
    {"nom": {"$type": "string"}},
    [
        {"$set": {"nom": {"$toUpper": {"$trim": {"input": "$nom"}}}}}
    ]
)

print(f"{resultat.modified_count} patient(s) modifié(s).")
client.close()
