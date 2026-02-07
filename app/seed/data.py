CATEGORIES = [
    {
        "name": "Outils IA",
        "slug": "outils-ia",
        "description": "Découvrez les outils d'IA les plus populaires et comment les utiliser",
        "icon": "wrench",
        "display_order": 1,
    },
    {
        "name": "Actualités",
        "slug": "actualites",
        "description": "Les dernières nouvelles du monde de l'intelligence artificielle",
        "icon": "newspaper",
        "display_order": 2,
    },
    {
        "name": "Tutoriels",
        "slug": "tutoriels",
        "description": "Guides pratiques pour apprendre à utiliser l'IA",
        "icon": "book-open",
        "display_order": 3,
    },
    {
        "name": "Concepts fondamentaux",
        "slug": "concepts-fondamentaux",
        "description": "Comprendre les bases de l'intelligence artificielle",
        "icon": "lightbulb",
        "display_order": 4,
    },
    {
        "name": "Éthique",
        "slug": "ethique",
        "description": "Questions éthiques et sociétales liées à l'IA",
        "icon": "scale",
        "display_order": 5,
    },
    {
        "name": "Productivité",
        "slug": "productivite",
        "description": "Boostez votre productivité grâce à l'IA",
        "icon": "rocket",
        "display_order": 6,
    },
]

CONTENTS = [
    {
        "title": "Qu'est-ce que l'intelligence artificielle ?",
        "slug": "quest-ce-que-ia",
        "summary": "Une introduction simple et accessible à l'intelligence artificielle.",
        "body": """# Qu'est-ce que l'intelligence artificielle ?

L'intelligence artificielle (IA) est un domaine de l'informatique qui vise à créer des machines capables de simuler l'intelligence humaine.

## Les types d'IA

- **IA faible (étroite)** : conçue pour une tâche spécifique (ex: reconnaissance d'images)
- **IA forte (générale)** : capable de comprendre et apprendre n'importe quelle tâche intellectuelle (encore théorique)

## Comment ça marche ?

L'IA apprend à partir de **données**. Plus elle a de données, mieux elle peut identifier des **patterns** et faire des **prédictions**.

## Exemples du quotidien

- Les recommandations Netflix
- L'assistant vocal Siri ou Alexa
- La correction automatique de votre téléphone
- Les filtres photo sur Instagram
""",
        "content_type": "article",
        "difficulty": "debutant",
        "target_profiles": ["enfant", "ado", "etudiant", "jeune_pro", "professionnel", "senior"],
        "category_slug": "concepts-fondamentaux",
        "estimated_read_minutes": 5,
    },
    {
        "title": "ChatGPT : guide du débutant",
        "slug": "chatgpt-guide-debutant",
        "summary": "Apprenez à utiliser ChatGPT efficacement en quelques minutes.",
        "body": """# ChatGPT : guide du débutant

ChatGPT est un assistant conversationnel créé par OpenAI. Voici comment bien l'utiliser.

## Premiers pas

1. Rendez-vous sur chat.openai.com
2. Créez un compte gratuit
3. Tapez votre question ou demande

## Bonnes pratiques

- **Soyez précis** : au lieu de "parle-moi de l'IA", demandez "explique l'IA à un enfant de 10 ans"
- **Donnez du contexte** : précisez votre niveau et ce que vous cherchez
- **Itérez** : affinez votre demande si la réponse ne vous convient pas

## Ce que ChatGPT peut faire

- Répondre à des questions
- Rédiger des textes
- Traduire
- Coder
- Résumer des documents
""",
        "content_type": "tutoriel",
        "difficulty": "debutant",
        "target_profiles": ["ado", "etudiant", "jeune_pro", "professionnel", "senior"],
        "category_slug": "outils-ia",
        "estimated_read_minutes": 7,
    },
    {
        "title": "L'IA et l'éthique : les grands enjeux",
        "slug": "ia-ethique-grands-enjeux",
        "summary": "Comprendre les défis éthiques posés par l'intelligence artificielle.",
        "body": """# L'IA et l'éthique : les grands enjeux

L'IA soulève des questions fondamentales sur notre société.

## Les biais algorithmiques

Les IA apprennent à partir de données humaines, qui contiennent des biais. Un système de recrutement IA pourrait discriminer certains profils si les données d'entraînement sont biaisées.

## La vie privée

L'IA nécessite des données massives. Comment protéger la vie privée des individus tout en permettant l'innovation ?

## L'emploi

Certains métiers seront transformés ou remplacés par l'IA. Comment accompagner cette transition ?

## La responsabilité

Quand une IA prend une mauvaise décision (ex: voiture autonome), qui est responsable ?

## Les deepfakes

L'IA peut générer des images et vidéos fausses très réalistes. Comment lutter contre la désinformation ?
""",
        "content_type": "article",
        "difficulty": "intermediaire",
        "target_profiles": ["etudiant", "jeune_pro", "professionnel", "senior"],
        "category_slug": "ethique",
        "estimated_read_minutes": 8,
    },
    {
        "title": "5 outils IA pour booster votre productivité",
        "slug": "5-outils-ia-productivite",
        "summary": "Découvrez 5 outils d'IA qui peuvent transformer votre façon de travailler.",
        "body": """# 5 outils IA pour booster votre productivité

## 1. ChatGPT / Claude
Assistants conversationnels pour rédiger, résumer, brainstormer.

## 2. Notion AI
Intégré à Notion, il aide à rédiger, résumer et organiser vos notes.

## 3. Midjourney
Génération d'images à partir de descriptions textuelles.

## 4. Otter.ai
Transcription automatique de réunions et conversations.

## 5. GitHub Copilot
Assistant de programmation qui suggère du code en temps réel.

## Conseil

Commencez par un seul outil, maîtrisez-le, puis explorez les autres.
""",
        "content_type": "astuce",
        "difficulty": "debutant",
        "target_profiles": ["jeune_pro", "professionnel"],
        "category_slug": "productivite",
        "estimated_read_minutes": 5,
    },
    {
        "title": "Glossaire de l'IA",
        "slug": "glossaire-ia",
        "summary": "Les termes essentiels de l'intelligence artificielle expliqués simplement.",
        "body": """# Glossaire de l'IA

## A
- **Algorithme** : suite d'instructions pour résoudre un problème
- **Apprentissage automatique (Machine Learning)** : technique permettant à une machine d'apprendre à partir de données

## D
- **Deep Learning** : sous-domaine du machine learning utilisant des réseaux de neurones profonds
- **Dataset** : ensemble de données utilisé pour entraîner un modèle

## G
- **GPT** : Generative Pre-trained Transformer, architecture de modèle de langage

## L
- **LLM** : Large Language Model, modèle de langage de grande taille

## N
- **NLP** : Natural Language Processing, traitement du langage naturel
- **Réseau de neurones** : modèle informatique inspiré du cerveau humain

## P
- **Prompt** : instruction donnée à une IA pour obtenir une réponse
- **Paramètres** : valeurs internes d'un modèle ajustées pendant l'entraînement

## T
- **Token** : unité de texte traitée par un modèle de langage
- **Transformer** : architecture de réseau de neurones utilisée dans les LLMs modernes
""",
        "content_type": "glossaire",
        "difficulty": "debutant",
        "target_profiles": ["enfant", "ado", "etudiant", "jeune_pro", "professionnel", "senior"],
        "category_slug": "concepts-fondamentaux",
        "estimated_read_minutes": 6,
    },
]
