# CAHIER DES CHARGES
## Projet : YouLogiX – Plateforme de gestion logistique YouExpress

**Période :** Du 14/12/2026 au 18/12/2026  
**Date limite :** 18/12/2026 à 23h59  
**Modalité :** Travail individuel

---

# 1. Contexte du projet

YouExpress est une entreprise spécialisée dans la livraison de colis à l'échelle nationale au Maroc.

Actuellement, l'entreprise utilise des fichiers Excel et des documents papier pour gérer ses opérations logistiques. Cette méthode entraîne plusieurs problèmes : erreurs de saisie, perte d'informations, retards de livraison et absence de suivi en temps réel.

Le projet consiste à développer une application appelée **YouLogiX**, permettant de centraliser et de simplifier la gestion des opérations logistiques.

L'application doit permettre de gérer les clients, les destinataires, les livreurs, les zones et les colis, tout en assurant le suivi de chaque livraison.

# 2. Objectifs du projet

L'application doit permettre de :

- Centraliser les informations des clients, destinataires, livreurs, zones et colis.
- Gérer toutes les opérations liées aux colis.
- Suivre les différentes étapes de livraison.
- Rechercher et filtrer les colis selon leur statut et leur zone.
- Conserver l'historique des changements de statut.
- Assigner les colis aux livreurs.
- Fournir une API REST documentée.
- Intégrer un chatbot pour répondre aux questions des clients.

# 3. Les utilisateurs

L'application possède quatre types d'utilisateurs :

**Gestionnaire logistique**
- Gérer les clients, destinataires, livreurs et zones.
- Créer, modifier et supprimer des colis.
- Consulter tous les colis.
- Assigner les colis aux livreurs.
- Filtrer les colis par statut et par zone.

**Livreur**
- Consulter les colis qui lui sont assignés.
- Consulter les informations de livraison.
- Modifier le statut des colis.

**Client expéditeur**
- Créer une demande de livraison.
- Consulter ses colis.
- Suivre l'état de ses envois.
- Utiliser le chatbot de support.

**Destinataire**
- Consulter le statut de ses colis.
- Suivre ses livraisons.
- Utiliser le chatbot de support.

# 4. Fonctionnalités principales

## 4.1 Gestion des clients expéditeurs

- Ajouter un client.
- Consulter la liste des clients.
- Consulter un client par son identifiant.
- Modifier les informations d'un client.
- Supprimer un client.

## 4.2 Gestion des destinataires

- Ajouter un destinataire.
- Consulter la liste des destinataires.
- Consulter un destinataire par son identifiant.
- Modifier ses informations.
- Supprimer un destinataire.

## 4.3 Gestion des livreurs

- Ajouter un livreur.
- Consulter la liste des livreurs.
- Consulter un livreur par son identifiant.
- Modifier ses informations.
- Supprimer un livreur.
- Assigner un colis à un livreur.

## 4.4 Gestion des zones

- Ajouter une zone.
- Consulter la liste des zones.
- Consulter une zone par son identifiant.
- Modifier une zone.
- Supprimer une zone.

## 4.5 Gestion des colis

- Créer un colis.
- Consulter tous les colis.
- Consulter un colis par son identifiant.
- Modifier un colis.
- Supprimer un colis.
- Assigner un colis à un livreur.
- Filtrer les colis par statut et par zone.
- Consulter les colis d'un client.
- Consulter les colis d'un livreur.

Les statuts possibles sont :

1. Créé
2. Collecté
3. En stock
4. En transit
5. Livré

## 4.6 Historique des colis

Chaque colis possède un historique de suivi.

Une entrée doit être automatiquement ajoutée à l'historique :

- Lors de la création d'un colis.
- À chaque changement de statut.

L'historique contient :
- Identifiant du colis.
- Ancien statut.
- Nouveau statut.
- Date et heure du changement.
- Identifiant du livreur si disponible.

## 4.7 Chatbot de support

Intégrer un chatbot qui utilise un modèle d'intelligence artificielle déjà déployé via une API REST.

Utiliser HTTPX pour communiquer avec cette API.

Le chatbot doit pouvoir répondre aux questions simples concernant :
- Le fonctionnement du service.
- La signification des statuts.
- Le suivi et la réception des colis.
- Les démarches de livraison.

Ne pas développer ni entraîner un nouveau modèle d'intelligence artificielle.

# 5. Structure de la base de données

Utiliser PostgreSQL avec SQLAlchemy 2.

Les tables principales sont :

**ClientExpediteur**
- id
- nom
- prenom
- email
- telephone
- adresse

**Destinataire**
- id
- nom
- prenom
- email
- telephone
- adresse

**Livreur**
- id
- nom
- prenom
- telephone
- vehicule
- zone_assignee

**Zone**
- id
- nom
- code_postal

**Colis**
- id
- description
- poids
- statut
- id_livreur
- id_client_expediteur
- id_destinataire
- id_zone
- ville_destination

**HistoriqueStatut**
- id
- id_colis
- ancien_statut
- nouveau_statut
- timestamp
- id_livreur

Les relations entre les tables doivent être définies avec les clés étrangères SQLAlchemy.

# 6. Technologies utilisées

- Python
- FastAPI : création de l'API REST.
- Pydantic 2 : validation des données.
- SQLAlchemy 2 : gestion de la base de données.
- PostgreSQL : stockage des données.
- Alembic : migrations de la base de données.
- Pydantic Settings : gestion de la configuration.
- HTTPX : communication avec l'API du chatbot.
- Logging : journalisation des opérations.
- Git et GitHub : gestion du code source.
- Jira : suivi des tâches.

# 7. Architecture du projet

Utiliser une architecture monolithique modulaire organisée par fonctionnalité (Feature-Based Architecture).

Chaque module doit être indépendant et contenir ses propres fichiers :

- models.py : modèles SQLAlchemy.
- schemas.py : schémas Pydantic.
- mapper.py : conversion des modèles SQLAlchemy vers les schémas Pydantic.
- repository.py : opérations avec la base de données.
- service.py : logique métier.
- router.py : endpoints de l'API.

Les couches doivent respecter le flux suivant :

**Router → Service → Repository → Database**

Rôle de chaque couche :

- Router : reçoit les requêtes HTTP et retourne les réponses.
- Service : contient les règles métier.
- Repository : effectue les opérations CRUD sur la base de données.
- Mapper : transforme les objets SQLAlchemy en schémas Pydantic.
- Models : représentent les tables de la base de données.
- Schemas : définissent les données reçues et retournées par l'API.

Utiliser Depends() pour l'injection des dépendances.

# 8. Exigences techniques

- Utiliser FastAPI pour créer les endpoints REST.
- Utiliser Pydantic 2 pour valider les données.
- Utiliser SQLAlchemy 2 pour les opérations sur la base de données.
- Utiliser Alembic pour les migrations.
- Créer un mapper.py pour chaque module.
- Utiliser Depends() pour injecter les dépendances.
- Centraliser les exceptions métier.
- Utiliser des codes HTTP adaptés.
- Ajouter des logs pour les opérations importantes.
- Ajouter la pagination et le tri aux listes principales.
- Configurer le projet avec un fichier .env.
- Fournir un fichier .env.example.
- Ne jamais publier les informations sensibles sur GitHub.
- Respecter les conventions PEP 8.
- Ajouter des annotations de types aux fonctions.

# 9. Bonnes pratiques

Le code doit rester simple, lisible et facile à maintenir.

Respecter les règles suivantes :

- Ne pas mettre de logique métier dans les routers.
- Ne pas mettre de logique métier dans les repositories.
- Ne pas mélanger les différentes couches.
- Éviter les fonctions trop longues.
- Utiliser des noms de variables explicites.
- Éviter les abstractions inutiles.
- Éviter les design patterns complexes.
- Ne pas ajouter de fonctionnalités qui ne sont pas demandées.
- Préférer du code simple et directement compréhensible.

# 10. Documentation et tests

- Utiliser la documentation Swagger générée automatiquement par FastAPI.
- Vérifier les endpoints avec Swagger et/ou Postman.
- Vérifier les opérations CRUD.
- Vérifier la validation des données.
- Vérifier les exceptions métier.
- Vérifier l'ajout automatique des entrées dans l'historique.
- Vérifier les changements de statut et l'assignation des livreurs.

La documentation Swagger doit être accessible via :

`/docs`

# 11. Organisation du travail

Le projet doit être réalisé individuellement sur une période de cinq jours.

**Jour 1 :** Configuration du projet, base de données et modèles SQLAlchemy.

**Jour 2 :** Schémas Pydantic, mappers et repositories.

**Jour 3 :** Services, routers et injection des dépendances.

**Jour 4 :** Gestion des exceptions, historique, logs et chatbot.

**Jour 5 :** Tests, corrections et documentation.

# 12. Résultat attendu

À la fin du projet, disposer d'une application FastAPI fonctionnelle permettant de gérer les opérations logistiques de YouExpress.

L'application doit proposer :
- Une API REST fonctionnelle.
- Une base de données PostgreSQL structurée.
- Les opérations CRUD pour les modules principaux.
- Un système de suivi des colis.
- Un historique automatique des statuts.
- Une gestion des livreurs et des zones.
- Une documentation Swagger.
- Un chatbot connecté à une API d'IA existante.

Le projet doit être simple, fonctionnel, bien organisé et facile à expliquer.

# Guide simple de démarrage

## Installation

1. Créer et activer un environnement virtuel Python.
2. Installer les dépendances : `pip install -r requirements.txt`
3. Copier `.env.example` vers `.env`.
4. Remplacer `DATABASE_URL` par la connexion PostgreSQL locale.
5. Appliquer les migrations : `alembic upgrade head`
6. Démarrer l'API : `uvicorn app.main:app --reload`

## Utilisation

- Documentation Swagger : `http://127.0.0.1:8000/docs`
- Vérification de l'application : `GET /`
- Gestion des clients : `/clients`
- Gestion des destinataires : `/destinataires`
- Gestion des livreurs : `/livreurs`
- Gestion des zones : `/zones`
- Gestion des colis : `/colis`
- Historique d'un colis : `GET /colis/{colis_id}/historique`
- Chatbot : `POST /chatbot`

Pour utiliser une API d'intelligence artificielle existante, renseigner `CHATBOT_API_URL` et éventuellement `CHATBOT_API_KEY` dans `.env`. Sans ces informations, le chatbot répond avec des réponses locales simples.