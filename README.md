# CreditRisk-scoring

Le dictionnaire complet des variables est disponible dans [`data_dictionary.md`](credit-risk-scoring-with-logistic-regression/data_dictionary.md). Il indique, pour chaque colonne, sa signification métier et si elle est candidate, à exclure ou réservée à l'entraînement.

## Modèles de référence

Deux premiers modèles ont été entraînés sur les **70 638 lignes étiquetées** :

| Modèle | ROC-AUC | Average precision | Balanced accuracy |
|---|---:|---:|---:|
| RidgeClassifier | 0.6891 | 0.1206 | 0.6341 |
| Régression logistique | 0.6860 | 0.1209 | 0.6319 |

Le script reproductible est [`train_baselines.py`](credit-risk-scoring-with-logistic-regression/train_baselines.py) et le rapport détaillé est [`baseline_report.json`](credit-risk-scoring-with-logistic-regression/artifacts/baseline_report.json). Les modèles sauvegardés se trouvent dans le dossier `artifacts`.

Ces résultats sont une première référence. Ridge est légèrement meilleur selon le ROC-AUC, tandis que la régression logistique est légèrement meilleure selon l'average precision ; le choix final dépendra de la métrique officielle de la compétition et du seuil de décision retenu.

### Régression logistique finale

Une recherche rapide de régularisation (`C=0.1` et `C=1.0`) a retenu `C=0.1` selon le ROC-AUC (0.6895 contre 0.6894). Le modèle final a ensuite été réentraîné sur les **70 638 lignes étiquetées** et a produit **20 000 prédictions** pour `data_to_score.csv`.

- Modèle final : [`logistic_regression_final.joblib`](credit-risk-scoring-with-logistic-regression/artifacts/logistic_regression_final.joblib)
- Prédictions Kaggle : [`submission_logistic.csv`](credit-risk-scoring-with-logistic-regression/artifacts/submission_logistic.csv)
- Rapport : [`final_logistic_report.json`](credit-risk-scoring-with-logistic-regression/artifacts/final_logistic_report.json)

Le devoir demande au moins **0,745 AUC**. Le modèle logistique de référence (0,6895) et la variante avec ratios métier et transformations non linéaires (environ 0,6948 AUC) sont donc encore insuffisants pour ce seuil. Ces scores doivent rester des références ; il faut poursuivre l'amélioration avant la soumission finale, probablement avec une sélection/ingénierie de variables plus poussée ou un modèle non linéaire si le règlement l'autorise.

## QUID de la compétition

### Q — Question : prédire quoi, pour quel usage ?

La compétition Kaggle **Credit Risk Scoring with Logistic Regression 2026** cherche à estimer le risque qu'un demandeur ne rembourse pas son crédit. Cette information aide le décideur à traiter les demandes de manière cohérente, à repérer les dossiers nécessitant une attention particulière et à limiter les pertes.

Le résultat est une **probabilité de défaut** entre 0 et 1. Elle éclaire la décision, mais ne remplace pas l'analyse humaine du dossier.

### U — Univers : quelles observations, disponibles quand ?

L'univers étudié est constitué de personnes demandant un crédit. Chaque dossier, identifié par `SK_ID_CURR`, décrit la situation financière et personnelle du demandeur : revenus, montant demandé, emploi, logement, charges et éléments connus de son historique de crédit.

Le fichier [`data_to_score.csv`](credit-risk-scoring-with-logistic-regression/data_to_score.csv) représente les demandes à examiner. Ces informations sont disponibles au moment de l'étude du dossier, avant la décision d'accorder le crédit.

### I — Indicateurs : quelle métrique et quelle référence ?

Les indicateurs utiles au décideur sont le niveau de risque estimé et la capacité du modèle à bien différencier les dossiers peu risqués des dossiers risqués. La référence est le comportement réellement observé sur des crédits comparables : remboursement ou défaut.

Le modèle doit surtout être fiable, compréhensible et cohérent avec le niveau de risque que l'organisation accepte. Une mauvaise décision peut soit exposer la banque à un défaut, soit refuser à tort un crédit viable.

### D — Décision : quel modèle retenir et pourquoi ?

La décision consiste à comparer le risque estimé à un seuil défini par la politique de crédit. Par exemple : dossier à faible risque, dossier à revoir, ou dossier à risque élevé. Le seuil ne doit pas être choisi uniquement pour obtenir un bon score : il dépend du coût d'un défaut, du coût d'un refus et du niveau de prudence souhaité.

La régression logistique est retenue comme outil d'aide parce qu'elle produit une probabilité facile à interpréter et à justifier. La décision finale reste sous la responsabilité de l'organisation et peut intégrer des contrôles ou des informations complémentaires.
