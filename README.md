
# TP1 – Analyse Lexicale avec les Expressions Régulières

**Réalisé par : YOUB ABDELILLAH**

## 1. Présentation du TP

Ce travail pratique a pour objectif de comprendre le fonctionnement de l'analyse lexicale (Lexical Analysis) et de développer un analyseur lexical en Python en utilisant les expressions régulières (Regular Expressions).

L'analyseur lit un programme source et identifie les différents éléments lexicaux appelés tokens.

## 2. Objectifs

- Comprendre les notions de tokens, lexèmes et patterns.
- Identifier les mots-clés, identificateurs et nombres.
- Reconnaître les opérateurs et les séparateurs.
- Détecter les erreurs lexicales.
- Gérer les commentaires et les numéros de ligne.
- Appliquer le principe du Maximal Munch.

## 3. Technologies utilisées

- **Langage :** Python 3
- **Bibliothèque :** `re` (Regular Expressions)
- **Outils :** Visual Studio Code / PowerShell
- **Gestion de versions :** Git et GitHub

## 4. Fonctionnalités

L'analyseur lexical permet de :

- Reconnaître les mots-clés : `if`, `else`, `while`, `int`, `float`.
- Identifier les identificateurs.
- Reconnaître les nombres entiers et réels.
- Identifier les opérateurs arithmétiques et relationnels.
- Reconnaître l'opérateur d'affectation.
- Identifier les séparateurs.
- Ignorer les espaces et les commentaires sur une seule ligne.
- Détecter les caractères invalides.
- Afficher les tokens avec leurs positions et numéros de ligne.
- Calculer des statistiques sur les tokens.
- Enregistrer les résultats dans des fichiers TXT et JSON.

## 5. Installation et exécution

Aucune installation de bibliothèque externe n'est nécessaire.

Exécuter le programme avec la commande :

```bash
python main.py
```

## 6. Tests

Le programme propose plusieurs tests prédéfinis ainsi qu'une option pour analyser un code personnalisé ou un fichier source externe.

Les résultats affichent les tokens reconnus, les erreurs lexicales et les statistiques.

## 7. Conclusion

Ce TP nous a permis de mettre en pratique les concepts fondamentaux de l'analyse lexicale et de comprendre comment les expressions régulières peuvent être utilisées pour reconnaître les différents éléments d'un langage de programmation.
