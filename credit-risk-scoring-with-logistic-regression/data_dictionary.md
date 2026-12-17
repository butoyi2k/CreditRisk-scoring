# Dictionnaire des variables

Ce dictionnaire recense les colonnes presentes dans les fichiers de la competition locale. Il sert a distinguer les variables utilisables pour estimer le risque de defaut de celles qui doivent etre exclues.

> Constat : data.csv contient 198 colonnes et data_to_score.csv en contient 196. Le nombre de 394 colonnes ne correspond pas aux fichiers actuellement presents dans le projet.

## Regle de lecture

- Candidate : peut etre utilisee apres traitement des valeurs manquantes et des variables categorielles.
- Exclure : ne doit pas servir de variable explicative, notamment pour eviter une fuite d information.
- Cible : reponse connue uniquement dans les donnees historiques, utilisee pour apprendre le modele.
- Les colonnes TARGET, pd_old_model et APPLICATION_DECISION ne sont pas presentes dans data_to_score.csv.

| # | Colonne | Description metier | Utilisation prevue |
|---:|---|---|---|
| 1 | `SK_ID_CURR` | Identifiant unique du dossier | Exclure - identifiant |
| 2 | `TARGET` | Resultat a predire : defaut ou non-defaut | Cible - entrainement uniquement |
| 3 | `NAME_CONTRACT_TYPE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 4 | `CODE_GENDER` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 5 | `FLAG_OWN_CAR` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 6 | `FLAG_OWN_REALTY` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 7 | `CNT_CHILDREN` | Nombre ou compteur | Candidate - a utiliser apres preparation |
| 8 | `AMT_INCOME_TOTAL` | Montant financier | Candidate - a utiliser apres preparation |
| 9 | `AMT_CREDIT` | Montant financier | Candidate - a utiliser apres preparation |
| 10 | `AMT_ANNUITY` | Montant financier | Candidate - a utiliser apres preparation |
| 11 | `AMT_GOODS_PRICE` | Montant financier | Candidate - a utiliser apres preparation |
| 12 | `NAME_TYPE_SUITE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 13 | `NAME_INCOME_TYPE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 14 | `NAME_EDUCATION_TYPE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 15 | `NAME_FAMILY_STATUS` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 16 | `NAME_HOUSING_TYPE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 17 | `REGION_POPULATION_RELATIVE` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 18 | `DAYS_BIRTH` | Nombre de jours relatif a un evenement | Candidate - a utiliser apres preparation |
| 19 | `DAYS_EMPLOYED` | Nombre de jours relatif a un evenement | Candidate - a utiliser apres preparation |
| 20 | `DAYS_REGISTRATION` | Nombre de jours relatif a un evenement | Candidate - a utiliser apres preparation |
| 21 | `DAYS_ID_PUBLISH` | Nombre de jours relatif a un evenement | Candidate - a utiliser apres preparation |
| 22 | `OWN_CAR_AGE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 23 | `FLAG_MOBIL` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 24 | `FLAG_EMP_PHONE` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 25 | `FLAG_WORK_PHONE` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 26 | `FLAG_CONT_MOBILE` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 27 | `FLAG_PHONE` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 28 | `FLAG_EMAIL` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 29 | `OCCUPATION_TYPE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 30 | `CNT_FAM_MEMBERS` | Nombre ou compteur | Candidate - a utiliser apres preparation |
| 31 | `REGION_RATING_CLIENT` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 32 | `REGION_RATING_CLIENT_W_CITY` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 33 | `WEEKDAY_APPR_PROCESS_START` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 34 | `HOUR_APPR_PROCESS_START` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 35 | `REG_REGION_NOT_LIVE_REGION` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 36 | `REG_REGION_NOT_WORK_REGION` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 37 | `LIVE_REGION_NOT_WORK_REGION` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 38 | `REG_CITY_NOT_LIVE_CITY` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 39 | `REG_CITY_NOT_WORK_CITY` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 40 | `LIVE_CITY_NOT_WORK_CITY` | Indicateur geographique ou regional | Candidate - a utiliser apres preparation |
| 41 | `ORGANIZATION_TYPE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 42 | `EXT_SOURCE_1` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 43 | `EXT_SOURCE_2` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 44 | `EXT_SOURCE_3` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 45 | `APARTMENTS_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 46 | `BASEMENTAREA_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 47 | `YEARS_BEGINEXPLUATATION_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 48 | `YEARS_BUILD_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 49 | `COMMONAREA_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 50 | `ELEVATORS_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 51 | `ENTRANCES_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 52 | `FLOORSMAX_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 53 | `FLOORSMIN_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 54 | `LANDAREA_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 55 | `LIVINGAPARTMENTS_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 56 | `LIVINGAREA_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 57 | `NONLIVINGAPARTMENTS_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 58 | `NONLIVINGAREA_AVG` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 59 | `APARTMENTS_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 60 | `BASEMENTAREA_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 61 | `YEARS_BEGINEXPLUATATION_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 62 | `YEARS_BUILD_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 63 | `COMMONAREA_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 64 | `ELEVATORS_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 65 | `ENTRANCES_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 66 | `FLOORSMAX_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 67 | `FLOORSMIN_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 68 | `LANDAREA_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 69 | `LIVINGAPARTMENTS_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 70 | `LIVINGAREA_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 71 | `NONLIVINGAPARTMENTS_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 72 | `NONLIVINGAREA_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 73 | `APARTMENTS_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 74 | `BASEMENTAREA_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 75 | `YEARS_BEGINEXPLUATATION_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 76 | `YEARS_BUILD_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 77 | `COMMONAREA_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 78 | `ELEVATORS_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 79 | `ENTRANCES_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 80 | `FLOORSMAX_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 81 | `FLOORSMIN_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 82 | `LANDAREA_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 83 | `LIVINGAPARTMENTS_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 84 | `LIVINGAREA_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 85 | `NONLIVINGAPARTMENTS_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 86 | `NONLIVINGAREA_MEDI` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 87 | `FONDKAPREMONT_MODE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 88 | `HOUSETYPE_MODE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 89 | `TOTALAREA_MODE` | Indicateur immobilier ou score externe | Candidate - a utiliser apres preparation |
| 90 | `WALLSMATERIAL_MODE` | Variable categorielle descriptive | Candidate - a utiliser apres preparation |
| 91 | `EMERGENCYSTATE_MODE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 92 | `OBS_30_CNT_SOCIAL_CIRCLE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 93 | `DEF_30_CNT_SOCIAL_CIRCLE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 94 | `OBS_60_CNT_SOCIAL_CIRCLE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 95 | `DEF_60_CNT_SOCIAL_CIRCLE` | Variable descriptive ou historique - definition a confirmer | Candidate - a utiliser apres preparation |
| 96 | `DAYS_LAST_PHONE_CHANGE` | Nombre de jours relatif a un evenement | Candidate - a utiliser apres preparation |
| 97 | `FLAG_DOCUMENT_2` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 98 | `FLAG_DOCUMENT_3` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 99 | `FLAG_DOCUMENT_4` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 100 | `FLAG_DOCUMENT_5` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 101 | `FLAG_DOCUMENT_6` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 102 | `FLAG_DOCUMENT_7` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 103 | `FLAG_DOCUMENT_8` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 104 | `FLAG_DOCUMENT_9` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 105 | `FLAG_DOCUMENT_10` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 106 | `FLAG_DOCUMENT_11` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 107 | `FLAG_DOCUMENT_12` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 108 | `FLAG_DOCUMENT_13` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 109 | `FLAG_DOCUMENT_14` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 110 | `FLAG_DOCUMENT_15` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 111 | `FLAG_DOCUMENT_16` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 112 | `FLAG_DOCUMENT_17` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 113 | `FLAG_DOCUMENT_18` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 114 | `FLAG_DOCUMENT_19` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 115 | `FLAG_DOCUMENT_20` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 116 | `FLAG_DOCUMENT_21` | Indicateur binaire (0/1) | Candidate - a utiliser apres preparation |
| 117 | `AMT_REQ_CREDIT_BUREAU_HOUR` | Montant financier | Candidate - a utiliser apres preparation |
| 118 | `AMT_REQ_CREDIT_BUREAU_DAY` | Montant financier | Candidate - a utiliser apres preparation |
| 119 | `AMT_REQ_CREDIT_BUREAU_WEEK` | Montant financier | Candidate - a utiliser apres preparation |
| 120 | `AMT_REQ_CREDIT_BUREAU_MON` | Montant financier | Candidate - a utiliser apres preparation |
| 121 | `AMT_REQ_CREDIT_BUREAU_QRT` | Montant financier | Candidate - a utiliser apres preparation |
| 122 | `AMT_REQ_CREDIT_BUREAU_YEAR` | Montant financier | Candidate - a utiliser apres preparation |
| 123 | `MIN_AMTCR_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 124 | `MAX_AMTCR_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 125 | `MEAN_AMTCR_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 126 | `MEDIAN_AMTCR_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 127 | `STD_AMTCR_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 128 | `MIN_AMTCR_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 129 | `MAX_AMTCR_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 130 | `MEAN_AMTCR_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 131 | `MEDIAN_AMTCR_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 132 | `STD_AMTCR_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 133 | `MIN_AMTCR_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 134 | `MAX_AMTCR_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 135 | `MEAN_AMTCR_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 136 | `MEDIAN_AMTCR_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 137 | `STD_AMTCR_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 138 | `MIN_AMTCR_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 139 | `MAX_AMTCR_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 140 | `MEAN_AMTCR_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 141 | `MEDIAN_AMTCR_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 142 | `STD_AMTCR_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 143 | `MIN_AMTCR_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 144 | `MAX_AMTCR_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 145 | `MEAN_AMTCR_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 146 | `MEDIAN_AMTCR_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 147 | `STD_AMTCR_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 148 | `MIN_AMTCR_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 149 | `MAX_AMTCR_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 150 | `MEAN_AMTCR_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 151 | `MEDIAN_AMTCR_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 152 | `STD_AMTCR_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 153 | `MIN_DPD_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 154 | `MAX_DPD_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 155 | `MEAN_DPD_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 156 | `MEDIAN_DPD_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 157 | `STD_DPD_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 158 | `MIN_DPD_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 159 | `MAX_DPD_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 160 | `MEAN_DPD_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 161 | `MEDIAN_DPD_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 162 | `STD_DPD_0M_6M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 163 | `MIN_DPD_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 164 | `MAX_DPD_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 165 | `MEAN_DPD_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 166 | `MEDIAN_DPD_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 167 | `STD_DPD_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 168 | `MIN_DPD_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 169 | `MAX_DPD_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 170 | `MEAN_DPD_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 171 | `MEDIAN_DPD_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 172 | `STD_DPD_0M_6M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 173 | `MIN_DPD_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 174 | `MAX_DPD_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 175 | `MEAN_DPD_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 176 | `MEDIAN_DPD_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 177 | `STD_DPD_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 178 | `MIN_DPD_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 179 | `MAX_DPD_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 180 | `MEAN_DPD_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 181 | `MEDIAN_DPD_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 182 | `STD_DPD_0M_6M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 183 | `MEAN_AMTCR_1M_3M_DIV_MEAN_AMTCR_3M_12M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 184 | `MEAN_AMTCR_1M_3M_TYPE_EQ_ACTIVE_DIV_MEAN_AMTCR_3M_12M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 185 | `MEAN_AMTCR_1M_3M_TYPE_EQ_CLOSED_DIV_MEAN_AMTCR_3M_12M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 186 | `MEAN_AMTCR_OVERDUE_0M_INFM_DIV_MEAN_AMTCR_0M_INFM` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 187 | `MEAN_AMTCR_OVERDUE_0M_12M_DIV_MEAN_AMTCR_0M_12M` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 188 | `MEAN_AMTCR_OVERDUE_0M_INFM_TYPE_EQ_ACTIVE_DIV_MEAN_AMTCR_0M_INFM_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 189 | `MEAN_AMTCR_OVERDUE_0M_12M_TYPE_EQ_ACTIVE_DIV_MEAN_AMTCR_0M_12M_TYPE_EQ_ACTIVE` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 190 | `MEAN_AMTCR_OVERDUE_0M_INFM_TYPE_EQ_CLOSED_DIV_MEAN_AMTCR_0M_INFM_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 191 | `MEAN_AMTCR_OVERDUE_0M_12M_TYPE_EQ_CLOSED_DIV_MEAN_AMTCR_0M_12M_TYPE_EQ_CLOSED` | Statistique resumee de l historique | Candidate - a utiliser apres preparation |
| 192 | `FIRST_TRANSACTION_TIME_MONTHS` | Information temporelle ou date derivee | Candidate - a utiliser apres preparation |
| 193 | `LAST_TRANSACTION_TIME_MONTHS` | Information temporelle ou date derivee | Candidate - a utiliser apres preparation |
| 194 | `TIME` | Information temporelle ou date derivee | Candidate - a utiliser apres preparation |
| 195 | `DAY` | Information temporelle ou date derivee | Candidate - a utiliser apres preparation |
| 196 | `MONTH` | Information temporelle ou date derivee | Candidate - a utiliser apres preparation |
| 197 | `pd_old_model` | Probabilite ou sortie d un ancien modele | Exclure - fuite ou decision deja connue |
| 198 | `APPLICATION_DECISION` | Decision existante dans les donnees historiques | Exclure - fuite ou decision deja connue |
