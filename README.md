# Assistant IA local avec Docker Compose

Assistant de discussion qui tourne entièrement en local : une interface Streamlit (`web`) qui interroge un modèle de langage servi par Ollama (`ollama`).

## Lancer le projet

docker compose up -d --build
docker compose exec ollama ollama pull llama3.2:1b

## Utilisation

Ouvrir http://localhost:8501 dans un navigateur.

## Compte-rendu

Le compte-rendu du TP est disponible dans [rapport/TP_IA_docker_HamidouBa.pdf](rapport/TP_IA_docker_Hadiza_Hamidou_Ba.pdf).