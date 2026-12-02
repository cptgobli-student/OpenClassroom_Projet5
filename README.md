# OpenClassroom_Projet5
Il s'agit des travaux du projet 5 de la formation

# Contexte
Migration de données de santé: A partir des données de https://www.kaggle.com/datasets/prasad22/healthcare-dataset/data?select=healthcare_dataset.csv
il s'agit de construire une base de données sous docker MongoDB hébergée sous AWS

# Prérequis
- importer le fichier de données healthcare_dataset.csv sur le serveur
- importer le script import_csv.py
- importer le script verifier_csv.py
- importer le script normalisation_nom.py
- importer le compose.yml
- importer le dsn.ini

# mettez à jour le dsn.ini avec les informations souhaitées
# Créer le container 
sudo docker compose up -d

# tester la base du container
sudo docker exec -it  {Nom_Container} mongosh

# Initier la base "hospitalDB"

	use hospitalDB
	
	db.createCollection("admissions")
	db.createCollection("administrations")
	db.createCollection("patients")
# Créer les comptes et roles 
	db.createRole({
	  role: "administrateur",
	  privileges: [
		{ resource: { db: "hospitalDB", collection: "" }, actions: ["find", "insert", "update", "remove"] }
	  ],
	  roles: []
	})

	db.createRole({
	  role: "utilisateur",
	  privileges: [
		{ resource: { db: "hospitalDB", collection: "" }, actions: ["find"] }
	  ],
	  roles: []
	})

	db.createUser({
	  user: "admin",
	  pwd: passwordPrompt(),
	  roles: [{ role: "administrateur", db: "hospitalDB" }]
	})

	db.createUser({
	  user: "user",
	  pwd: passwordPrompt(),
	  roles: [{ role: "utilisateur", db: "hospitalDB" }]
	})
# Importer les données
        sudo python3 import_csv.py data/healthcare_dataset.csv	
# Vérifier les données de la source: génère un rapport
	sudo python3 verifier_csv.py ./data/healthcare_dataset.csv
# Normaliser les noms patients
	sudo python3 normalisation_nom.py

