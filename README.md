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

## Guide de présentation et de démonstration

### Présenter le projet

> YouLogiX est une API de gestion logistique construite avec FastAPI. Elle centralise les clients, les destinataires, les livreurs, les zones et les colis. Le suivi d'un colis est conservé dans un historique de statuts.

Présentez ensuite le choix d'architecture : le projet est un monolithe modulaire organisé par fonctionnalité. Chaque module métier possède ses routes, ses schémas, ses modèles, son repository, son service et son mapper. Cette organisation garde le déploiement simple tout en séparant les responsabilités.

```mermaid
flowchart LR
	User[Gestionnaire ou client API] --> Router[FastAPI Router]
	Router -->|Depends| Service[Service métier]
	Service --> Repository[Repository]
	Repository --> Session[SQLAlchemy Session]
	Session --> PostgreSQL[(PostgreSQL)]
	Service --> Mapper[Mapper SQLAlchemy vers Pydantic]
	Mapper --> Response[Réponse JSON validée]
	Alembic[Alembic] --> PostgreSQL
	ChatRouter[Routeur chatbot] --> ChatService[Service chatbot]
	ChatService -->|HTTPX| AI[API IA externe, si configurée]
```

Décrivez le trajet d'une requête avec un exemple concret : le routeur valide et reçoit la requête, `Depends()` fournit le service et la session, le service applique les règles métier, le repository exécute les opérations SQL, puis le mapper transforme le résultat en réponse Pydantic. Les exceptions métier sont converties en réponses HTTP par le gestionnaire central.

### Préparer la démonstration

La démonstration utilise la base PostgreSQL configurée dans `.env`. Vérifiez que PostgreSQL est démarré, que `DATABASE_URL` pointe vers cette base, puis appliquez le schéma avant de lancer l'API :

```bash
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Ouvrez ensuite `http://127.0.0.1:8000/docs`. Swagger est le moyen le plus simple de montrer les routes et leurs schémas sans installer Postman. Les identifiants créés pendant la démonstration doivent être réutilisés dans les étapes suivantes.

### Déroulé conseillé

1. **Montrer la documentation** : ouvrez `/docs`, expliquez les groupes Clients, Destinataires, Livreurs, Zones, Colis et Chatbot, puis montrez les schémas d'entrée et de sortie.
2. **Créer les données de référence** : créez un client expéditeur, un destinataire, un livreur et une zone. Gardez leurs identifiants pour les appels suivants.
3. **Créer un colis** : appelez `POST /colis` avec une description, un poids positif, les identifiants du client, du destinataire et de la zone, ainsi qu'une ville de destination. Vérifiez que la réponse contient le statut initial `Créé`.
4. **Montrer l'historique automatique** : appelez `GET /colis/{colis_id}/historique` et montrez l'entrée créée avec le colis.
5. **Faire avancer le suivi** : appelez `PATCH /colis/{colis_id}` avec `{"statut":"Collecté"}`, puis relisez l'historique pour montrer l'ancien et le nouveau statut.
6. **Affecter un livreur et filtrer** : appelez `PATCH /colis/{colis_id}/assign` avec `{"id_livreur":<livreur_id>}`, puis utilisez `GET /colis?statut=Collecté&zone_id=<zone_id>`.
7. **Conclure par le chatbot** : appelez `POST /chatbot` depuis Swagger. Sans `CHATBOT_API_URL`, l'application utilise ses réponses locales simples; avec cette configuration, elle peut appeler l'API externe.

### Vérification actuelle et limites à annoncer

Lors de la dernière vérification, la compilation Python, l'import de l'application, `/`, `/docs` et `/openapi.json` ont fonctionné. En revanche, la base configurée n'a pas encore reçu la migration : un appel à `GET /colis` échoue tant que `alembic upgrade head` n'a pas été exécuté sur la base de démonstration.

La Partie 2 décrite dans le cahier des charges reste à développer : authentification JWT, rôles et contrôle de propriété, endpoint public de suivi, tests automatisés avec rapport de couverture et configuration Docker. Ne présentez pas ces éléments comme déjà disponibles. Il n'y a pas encore de suite de tests ni de configuration Docker dans le dépôt.

### Questions possibles

- **Pourquoi séparer Service et Repository ?** Le service porte les règles métier; le repository encapsule les requêtes SQL. Cela rend le flux lisible et facilite les tests unitaires avec un repository simulé.
- **Comment l'historique est-il alimenté ?** Le repository ajoute une entrée initiale à la création du colis; le service demande une nouvelle entrée lorsqu'un statut change.
- **Où voir les contrats de l'API ?** Dans Swagger (`/docs`) et dans les schémas Pydantic de chaque module.
- **Que faut-il terminer avant une mise en production ?** La Partie 2 de sécurité, les tests, Docker et une configuration de base PostgreSQL déployée et migrée.
## Implémentations expliquées une par une

Cette section sert de script pour la soutenance. Pour chaque fonctionnalité, un extrait de code réel est présenté avec la phrase exacte à prononcer.

### 1. Configuration de l'application

**Fichier :** `app/core/config.py`

```python
class Settings(BaseSettings):
    app_name: str = "YouLogiX API"
    debug: bool = False
    database_url: str
    chatbot_api_url: str | None = None
    chatbot_api_key: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
```

**À expliquer :** `Pydantic Settings` lit les variables depuis `.env`. `DATABASE_URL` est obligatoire, tandis que les paramètres du chatbot sont optionnels. Le cache `lru_cache` évite de recharger la configuration à chaque requête.

**À démontrer :** ouvrir `.env.example`, montrer qu'il contient des valeurs d'exemple sans secret réel, puis expliquer que `.env` est exclu par `.gitignore`.

### 2. Connexion à PostgreSQL

**Fichier :** `app/core/database.py`

```python
engine = create_engine(
    settings.database_url,
    echo=settings.debug,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)


def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**À expliquer :** SQLAlchemy crée le moteur PostgreSQL à partir de la configuration. `SessionLocal` crée une session par unité de travail. `get_db()` ouvre une session et la ferme systématiquement après la requête, même en cas d'erreur.

**À démontrer :** montrer que `Depends(get_db)` est utilisé dans les routes. La base est donc injectée dans les repositories, sans créer une connexion directement dans le router.

### 3. Modèles SQLAlchemy

**Fichier principal :** `app/modules/colis/models.py`

```python
class Colis(Base):
    __tablename__ = "colis"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    poids: Mapped[float] = mapped_column(Float, nullable=False)
    statut: Mapped[str] = mapped_column(String(30), nullable=False, default="Créé")
    id_livreur: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id", ondelete="SET NULL"),
        nullable=True,
    )
    id_client_expediteur: Mapped[int] = mapped_column(
        ForeignKey("clients_expediteurs.id", ondelete="RESTRICT"),
        nullable=False,
    )
```

**À expliquer :** chaque classe correspond à une table. Les clés étrangères relient un colis à un client, un destinataire, une zone et éventuellement un livreur. `SET NULL` évite qu'une suppression de livreur supprime son historique ou son colis, tandis que `RESTRICT` protège les données liées obligatoires.

**À démontrer :** ouvrir les modèles `ClientExpediteur`, `Destinataire`, `Livreur`, `Zone`, `Colis` et `HistoriqueStatut`. Montrer que la migration Alembic crée les mêmes tables.

### 4. Schémas Pydantic

**Fichier :** `app/modules/colis/schemas.py`

```python
StatutColis = Literal["Créé", "Collecté", "En stock", "En transit", "Livré"]


class ColisCreate(BaseModel):
    description: str
    poids: float = Field(gt=0)
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    ville_destination: str
```

**À expliquer :** Pydantic 2 valide les données avant l'entrée dans la logique métier. Le poids doit être strictement positif et le statut est limité aux valeurs autorisées. Les classes `Create`, `Update` et `Response` séparent les données reçues, les modifications optionnelles et les données renvoyées.

**À démontrer :** envoyer un poids négatif dans Swagger. L'API doit rejeter la requête avec un code HTTP `422` avant toute création en base.

### 5. Mapping explicite

**Fichier :** `app/modules/colis/mapper.py`

```python
def colis_to_response(colis: Colis) -> ColisResponse:
    return ColisResponse(
        id=colis.id,
        description=colis.description,
        poids=colis.poids,
        statut=colis.statut,
        id_livreur=colis.id_livreur,
        id_client_expediteur=colis.id_client_expediteur,
        id_destinataire=colis.id_destinataire,
        id_zone=colis.id_zone,
        ville_destination=colis.ville_destination,
    )
```

**À expliquer :** le mapper transforme explicitement une entité SQLAlchemy en schéma Pydantic. Il évite d'exposer directement les objets ORM et garantit que la réponse JSON possède uniquement les champs prévus.

**À démontrer :** ouvrir `ColisResponse` dans Swagger puis montrer que toutes les valeurs affichées viennent du mapper.

### 6. Repository

**Fichier :** `app/modules/colis/repository.py`

```python
def create(self, colis: Colis) -> Colis:
    self.db.add(colis)
    self.db.flush()
    history = HistoriqueStatut(
        id_colis=colis.id,
        ancien_statut=None,
        nouveau_statut="Créé",
        id_livreur=colis.id_livreur,
    )
    self.db.add(history)
    self.db.commit()
    self.db.refresh(colis)
    return colis
```

**À expliquer :** le repository connaît SQLAlchemy mais pas les routes HTTP. Ici, `flush()` permet d'obtenir l'identifiant du colis avant d'insérer son historique. `commit()` valide atomiquement la création du colis et sa première entrée d'historique.

**À démontrer :** expliquer que ce n'est pas une fonction FastAPI; elle peut être testée séparément ou remplacée par un repository simulé dans les tests unitaires.

### 7. Service métier

**Fichier :** `app/modules/colis/service.py`

```python
def create_colis(self, data: ColisCreate) -> ColisResponse:
    self._check_related_records(data)
    colis = Colis(**data.model_dump(), statut="Créé")
    created_colis = self.repository.create(colis)
    logger.info("Colis created: id=%s", created_colis.id)
    return colis_to_response(created_colis)
```

**À expliquer :** le service contient les règles métier. Pour créer un colis, il vérifie d'abord que le client, le destinataire et la zone existent. Ensuite seulement, il construit l'entité avec le statut initial `Créé`, appelle le repository et écrit un log.

**À démontrer :** envoyer une création avec un `id_zone` inexistant. Le service doit produire une exception métier `404` plutôt qu'une erreur technique SQLAlchemy.

### 8. Exceptions métier centralisées

**Fichier :** `app/core/exceptions.py`

```python
class NotFoundException(YouLogiXException):
    def __init__(self, resource: str, resource_id: int) -> None:
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{resource} with id {resource_id} not found",
        )
```

**À expliquer :** les exceptions métier sont centralisées pour avoir des réponses HTTP cohérentes. `NotFoundException` renvoie `404` et les doublons sont prévus via des exceptions de conflit `409`.

**À démontrer :** appeler un identifiant qui n'existe pas. Montrer le code HTTP, le format JSON et le gestionnaire d'exception enregistré dans `app/main.py`.

### 9. Injection de dépendances

**Fichier :** `app/modules/colis/router.py`

```python
def get_colis_service(db: Session = Depends(get_db)) -> ColisService:
    return ColisService(ColisRepository(db))


@router.post("", response_model=ColisResponse, status_code=201)
def create_colis(
    data: ColisCreate,
    service: ColisService = Depends(get_colis_service),
) -> ColisResponse:
    return service.create_colis(data)
```

**À expliquer :** FastAPI appelle `get_db()`, crée le service et injecte ses dépendances dans la route. Le router reste léger : il reçoit les données, appelle le service et renvoie un modèle Pydantic.

**À démontrer :** ouvrir Swagger et montrer que les paramètres FastAPI, les modèles Pydantic et le code de statut sont documentés automatiquement.

### 10. CRUD et historique des colis

**À expliquer :** le module colis fournit la création, la lecture, la modification, la suppression, l'affectation à un livreur et la consultation de l'historique.

**Exemple de changement de statut :**

```python
old_status = colis.statut
updates = data.model_dump(exclude_unset=True)

for field, value in updates.items():
    setattr(colis, field, value)

updated_colis = self.repository.update(colis)

if "statut" in updates and updates["statut"] != old_status:
    self.repository.add_status_history(
        updated_colis,
        ancien_statut=old_status,
        nouveau_statut=updates["statut"],
    )
```

**À démontrer :** modifier `Créé` vers `Collecté`, puis lire `/colis/{colis_id}/historique`. La réponse doit contenir l'ancien statut, le nouveau statut, la date et le livreur si disponible.

**Point à annoncer honnêtement :** les transitions sont actuellement limitées par le schéma Pydantic, mais aucun workflow ne bloque encore une transition illégale telle que `Livré` vers `Créé`. Cette amélioration reste prévue dans la Partie 2 métier.

### 11. Affectation d'un livreur

**Code du service :**

```python
def assign_livreur(self, colis_id: int, livreur_id: int) -> ColisResponse:
    colis = self.repository.get_by_id(colis_id)
    if colis is None:
        raise NotFoundException("Colis", colis_id)
    if not self.repository.related_id_exists(Livreur, livreur_id):
        raise NotFoundException("Livreur", livreur_id)

    colis.id_livreur = livreur_id
    updated_colis = self.repository.update(colis)
    return colis_to_response(updated_colis)
```

**À expliquer :** l'affectation vérifie d'abord que le colis et le livreur existent. Elle n'insère pas ensuite un identifiant invalide. Le changement est enregistré dans l'entité puis validé par SQLAlchemy.

**À démontrer :** affecter un livreur réel depuis Swagger, puis consulter le colis et vérifier que `id_livreur` contient cet identifiant.

### 12. Pagination et filtres

**Exemple de route :**

```python
@router.get("", response_model=list[ColisResponse])
def list_colis(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="id", pattern="^(id|poids|statut|ville_destination)$"),
    statut: StatutColis | None = None,
    zone_id: int | None = Query(default=None, ge=1),
):
    return service.list_colis(skip, limit, sort_by, statut, zone_id, None, None)
```

**À expliquer :** `skip` et `limit` offrent une pagination simple. Query valide les bornes et les champs de tri autorisés évitent l'injection SQL. Les filtres statut et zone sont appliqués côté repository.

**À démontrer :** appeler `/colis?skip=0&limit=5&sort_by=poids&statut=Collecté&zone_id=<id>` et expliquer chaque paramètre.

### 13. Chatbot HTTP

**Fichier :** `app/modules/chatbot/service.py`

```python
async def answer(self, message: str) -> str:
    if not self.settings.chatbot_api_url:
        return self._local_answer(message)

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.post(
            self.settings.chatbot_api_url,
            headers={"Authorization": f"Bearer {self.settings.chatbot_api_key}"}
            if self.settings.chatbot_api_key
            else {},
            json={"message": message},
        )
        response.raise_for_status()
```

**À expliquer :** HTTPX appelle une API IA déjà déployée. Si l'URL n'est pas configurée, le chatbot répond avec des règles locales simples. Le projet ne crée donc aucun modèle d'intelligence artificielle.

**À démontrer :** poser une question sur les statuts sans clé externe. Puis expliquer qu'ajouter `CHATBOT_API_URL` et éventuellement `CHATBOT_API_KEY` dans `.env` active l'appel externe.

### 14. Documentation Swagger

**Fichier :** `app/main.py`

```python
app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version="1.0.0",
)
```

**À expliquer :** FastAPI génère automatiquement OpenAPI à partir des routes, des types Pydantic et des paramètres `Query`. Swagger devient disponible sur `/docs` et fournit aussi le schéma complet sur `/openapi.json`.

**À démontrer :** ouvrir `/docs`, développer une route `POST`, montrer le corps JSON attendu, exécuter la route et lire la réponse.

### 15. Logs

**Exemple :**

```python
logger = logging.getLogger("youlogix.colis")
logger.info("Colis created: id=%s", created_colis.id)
logger.info("Colis status changed: id=%s from=%s to=%s", colis_id, old_status, new_status)
```

**À expliquer :** les opérations importantes sont enregistrées : création, modification, affectation et changement de statut. Cela facilite la traçabilité sans ajouter de système externe complexe.

**À démontrer :** effectuer une création ou un changement de statut puis montrer la ligne correspondante dans le terminal Uvicorn.

## Script complet de démonstration

### Commandes de démarrage

```bash
python -m pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

### JSON à utiliser

Créer une zone :

```json
{
  "nom": "Casablanca Centre",
  "code_postal": "20000"
}
```

Créer un client :

```json
{
  "nom": "Alami",
  "prenom": "Sara",
  "email": "sara@example.com",
  "telephone": "0600000000",
  "adresse": "Casablanca"
}
```

Créer un destinataire :

```json
{
  "nom": "Bennani",
  "prenom": "Yassine",
  "email": "yassine@example.com",
  "telephone": "0611111111",
  "adresse": "Rabat"
}
```

Créer un livreur :

```json
{
  "nom": "Idrissi",
  "prenom": "Omar",
  "telephone": "0622222222",
  "vehicule": "Moto",
  "zone_assignee": "Casablanca"
}
```

Créer un colis :

```json
{
  "description": "Carton de vêtements",
  "poids": 2.5,
  "id_client_expediteur": 1,
  "id_destinataire": 1,
  "id_zone": 1,
  "ville_destination": "Rabat"
}
```

### Vérifications dans Swagger

1. `GET /` doit répondre avec le statut `running`.
2. `GET /zones` doit afficher la zone créée.
3. `POST /colis` doit retourner le statut `Créé`.
4. `GET /colis/{id}/historique` doit afficher l'entrée initiale.
5. `PATCH /colis/{id}` avec `{"statut":"Collecté"}` doit changer le statut.
6. `PATCH /colis/{id}/assign` doit affecter un livreur valide.
7. `GET /colis?statut=Collecté&zone_id=1&limit=20` doit retourner les colis filtrés.
8. `POST /chatbot` doit répondre sans fournir ni entraîner un nouveau modèle.

## Tableau des fonctionnalités à présenter

| Fonctionnalité | Fichiers principaux | Action de démonstration |
|---|---|---|
| Configuration | `app/core/config.py`, `.env.example` | Montrer la lecture de `.env` |
| Base PostgreSQL | `app/core/database.py` | Montrer `get_db()` et Alembic |
| Modèles | `app/modules/*/models.py` | Expliquer les tables et relations |
| Validation | `app/modules/*/schemas.py` | Envoyer une donnée invalide |
| Mapping | `app/modules/*/mapper.py` | Expliquer SQLAlchemy vers Pydantic |
| Accès aux données | `app/modules/*/repository.py` | Montrer une requête SQLAlchemy |
| Règles métier | `app/modules/*/service.py` | Provoquer un identifiant inconnu |
| Endpoints | `app/modules/*/router.py` | Exécuter chaque route dans Swagger |
| Injection | `Depends(get_db)` | Suivre le chemin Router → Service → Repository |
| Historique | `colis/repository.py`, `colis/service.py` | Créer puis changer le statut |
| Filtrage | `colis/repository.py`, `colis/router.py` | Combiner statut, zone et pagination |
| Chatbot | `app/modules/chatbot/*` | Poser une question au support |
| Logs | `logging` dans les services | Lire les lignes produites |
| Documentation | `app/main.py`, `/docs` | Présenter Swagger |

## Limites actuellement visibles

Ne pas annoncer ces fonctionnalités comme implémentées :

- JWT et endpoints `/auth/register`, `/auth/login`, `/auth/me`.
- Hashage des mots de passe et modèle `Utilisateur`.
- RBAC avec gestionnaire, livreur et client expéditeur.
- Contrôle de propriété des colis.
- Endpoint public `/public/colis/{id}/statut`.
- Champs et filtres de priorité.
- Tests unitaires et d'intégration.
- Rapport de couverture pytest-cov.
- Dockerfile ou Docker Compose.

Pour une soutenance honnête, présenter ces éléments comme les prochaines étapes de la Partie 2, pas comme des fonctionnalités réalisées.