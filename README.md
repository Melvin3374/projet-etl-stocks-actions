# Projet ETL de Données Boursières 📈

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Metabase](https://img.shields.io/badge/Metabase-509488?style=for-the-badge&logo=metabase&logoColor=white)

## 📖 Description

Ce projet est un pipeline de données ETL (Extract, Transform, Load) simple conçu pour collecter périodiquement des données sur les cours de la bourse, les stocker dans une base de données, et les visualiser sur un tableau de bord.

Ce projet a été réalisé dans le cadre d'un exercice pratique de Data Engineering.

---

## 🏗️ Architecture

Le flux de données est le suivant :

**Yahoo Finance** `(Source)` ➔ **Script Python** `(Extract & Transform)` ➔ **PostgreSQL** `(Load/Stockage)` ➔ **Metabase** `(Visualisation)`

Un ordonnanceur (Planificateur de tâches Windows en local, `cron` sur un serveur) est chargé de lancer le script Python à intervalles réguliers.

---

## 🛠️ Technologies Utilisées

* **Langage** : Python 3
* **Bibliothèques Python** : `yfinance`, `psycopg2-binary`
* **Base de Données** : PostgreSQL
* **Orchestration** : Planificateur de Tâches (Windows) / cron (Linux)
* **Visualisation** : Metabase
* **Conteneurisation** : Docker

---

## 🚀 Prérequis

Avant de commencer, assurez-vous d'avoir installé :
* [Git](https://git-scm.com/)
* [Docker Desktop](https://www.docker.com/products/docker-desktop/)

---

## ⚙️ Installation et Configuration

Suivez ces étapes pour lancer le projet sur votre machine.

**1. Cloner le Dépôt**
```bash
git clone [https://github.com/VOTRE_NOM_UTILISATEUR/projet-etl-stocks.git](https://github.com/VOTRE_NOM_UTILISATEUR/projet-etl-stocks.git)
cd projet-etl-stocks
```