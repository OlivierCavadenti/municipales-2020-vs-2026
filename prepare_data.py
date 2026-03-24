import pandas as pd
import json

# === Mapping des nuances vers des blocs politiques ===
BLOC_MAP = {
    # Extrême gauche
    'LEXG': 'Extrême gauche', 'LFI': 'La France insoumise',
    'EXG': 'Extrême gauche', 'FI': 'La France insoumise',
    # Gauche
    'LCOM': 'PCF', 'LSOC': 'PS', 'LVEC': 'Écologistes', 'LUG': 'Union de la gauche',
    'LDVG': 'Divers gauche', 'LRDG': 'PRG', 'LECO': 'Écologistes',
    'COM': 'PCF', 'SOC': 'PS', 'VEC': 'Écologistes', 'DVG': 'Divers gauche',
    'ECO': 'Écologistes', 'RDG': 'PRG', 'PLP': 'Place Publique', 'GEN': 'Génération.s',
    # Centre / Macronisme
    'LREM': 'Renaissance', 'LREN': 'Renaissance', 'LMDM': 'MoDem', 'LHOR': 'Horizons',
    'LUC': 'Union du centre', 'LUDI': 'UDI', 'LDVC': 'Divers centre', 'LNC': 'Non classé',
    'REN': 'Renaissance', 'MDM': 'MoDem', 'HOR': 'Horizons', 'UDI': 'UDI', 'DVC': 'Divers centre',
    'PR': 'Parti Radical',
    # Droite
    'LLR': 'Les Républicains', 'LUD': 'Union de la droite', 'LDVD': 'Divers droite',
    'LDLF': 'Debout la France', 'LDSV': 'Droite souverainiste', 'LUDR': 'UDR',
    'LR': 'Les Républicains', 'DVD': 'Divers droite', 'DSV': 'Droite souverainiste',
    'UDR': 'UDR',
    # Extrême droite
    'LRN': 'Rassemblement National', 'LREC': 'Reconquête', 'LEXD': 'Extrême droite', 'LUXD': 'Union extrême droite',
    'RN': 'Rassemblement National', 'REC': 'Reconquête', 'EXD': 'Extrême droite',
    # Divers
    'LDIV': 'Divers', 'LREG': 'Régionalistes', 'LGJ': 'Gilets jaunes',
    'DIV': 'Divers', 'REG': 'Régionalistes', 'ANM': 'Animaliste',
    'NC': 'Non classé',
}

BLOC_LARGE = {
    'Extrême gauche': 'Extrême gauche', 'La France insoumise': 'Extrême gauche',
    'PCF': 'Gauche', 'PS': 'Gauche', 'Écologistes': 'Gauche', 'Union de la gauche': 'Gauche',
    'Divers gauche': 'Gauche', 'PRG': 'Gauche', 'Place Publique': 'Gauche', 'Génération.s': 'Gauche',
    'Renaissance': 'Centre / Majorité', 'MoDem': 'Centre / Majorité', 'Horizons': 'Centre / Majorité',
    'Union du centre': 'Centre / Majorité', 'UDI': 'Centre / Majorité', 'Divers centre': 'Centre / Majorité',
    'Parti Radical': 'Centre / Majorité',
    'Les Républicains': 'Droite', 'Union de la droite': 'Droite', 'Divers droite': 'Droite',
    'Debout la France': 'Droite', 'Droite souverainiste': 'Droite', 'UDR': 'Droite',
    'Rassemblement National': 'Extrême droite', 'Reconquête': 'Extrême droite',
    'Extrême droite': 'Extrême droite', 'Union extrême droite': 'Extrême droite',
    'Divers': 'Divers', 'Régionalistes': 'Divers', 'Gilets jaunes': 'Divers',
    'Non classé': 'Divers', 'Animaliste': 'Divers',
}

BLOC_COLORS = {
    'Extrême gauche': '#bb0000',
    'Gauche': '#ff6b6b',
    'Centre / Majorité': '#f0a030',
    'Droite': '#4a90d9',
    'Extrême droite': '#8b6914',
    'Divers': '#999999',
    'Sans étiquette': '#555555',
}

NUANCE_COLORS = {
    'Extrême gauche': '#8b0000', 'La France insoumise': '#cc0000',
    'PCF': '#dd0000', 'PS': '#ff69b4', 'Écologistes': '#00c853', 'Union de la gauche': '#e84393',
    'Divers gauche': '#fd79a8', 'PRG': '#e17055', 'Place Publique': '#d63031', 'Génération.s': '#e84393',
    'Renaissance': '#ffbe00', 'MoDem': '#ff9f43', 'Horizons': '#00b4d8', 'Union du centre': '#ffa502',
    'UDI': '#45b7d1', 'Divers centre': '#a29bfe', 'Parti Radical': '#fdcb6e',
    'Les Républicains': '#0052cc', 'Union de la droite': '#2e86de', 'Divers droite': '#6c5ce7',
    'Debout la France': '#2c3e50', 'Droite souverainiste': '#34495e', 'UDR': '#2c3e50',
    'Rassemblement National': '#2b4a8c', 'Reconquête': '#c0392b', 'Extrême droite': '#2d3436',
    'Union extrême droite': '#1e272e',
    'Divers': '#b2bec3', 'Régionalistes': '#a4b0be', 'Gilets jaunes': '#ffeaa7',
    'Non classé': '#dfe6e9', 'Animaliste': '#55efc4',
    'Sans étiquette': '#555555',
}

# === Load data ===
print("Loading general results...")
gen = pd.read_parquet('resultats_generaux.parquet')
gen_muni = gen[gen['id_election'].isin(['2020_muni_t1', '2026_muni_t1'])].copy()

print("Loading candidate results...")
cand = pd.read_parquet('resultats_candidats.parquet')
cand_muni = cand[cand['id_election'].isin(['2020_muni_t1', '2026_muni_t1'])].copy()

# Map nuances - distinguish null nuance (sans etiquette) from classified "Divers"
cand_muni['nuance_label'] = cand_muni['nuance'].map(BLOC_MAP)
cand_muni.loc[cand_muni['nuance'].isna(), 'nuance_label'] = 'Sans étiquette'
cand_muni['nuance_label'] = cand_muni['nuance_label'].fillna('Divers')
cand_muni['bloc'] = cand_muni['nuance_label'].map(BLOC_LARGE).fillna('Divers')
cand_muni.loc[cand_muni['nuance_label'] == 'Sans étiquette', 'bloc'] = 'Sans étiquette'

# === 1. Participation comparison by department ===
print("Computing participation by department...")
participation = gen_muni.groupby(['id_election', 'code_departement']).agg(
    inscrits=('inscrits', 'sum'),
    votants=('votants', 'sum'),
    abstentions=('abstentions', 'sum'),
    blancs=('blancs', 'sum'),
    nuls=('nuls', 'sum'),
    exprimes=('exprimes', 'sum'),
).reset_index()
participation['taux_participation'] = (participation['votants'] / participation['inscrits'] * 100).round(2)
participation['taux_abstention'] = (participation['abstentions'] / participation['inscrits'] * 100).round(2)

# National participation
nat_participation = gen_muni.groupby('id_election').agg(
    inscrits=('inscrits', 'sum'),
    votants=('votants', 'sum'),
    abstentions=('abstentions', 'sum'),
    blancs=('blancs', 'sum'),
    exprimes=('exprimes', 'sum'),
).reset_index()
nat_participation['taux_participation'] = (nat_participation['votants'] / nat_participation['inscrits'] * 100).round(2)

# === 2. Votes by bloc (national) ===
print("Computing votes by bloc...")
HIDDEN = {'Divers', 'Sans étiquette', 'Non classé', 'Gilets jaunes', 'Animaliste', 'Régionalistes'}
cand_visible = cand_muni[~cand_muni['nuance_label'].isin(HIDDEN) & ~cand_muni['bloc'].isin(HIDDEN)]

bloc_national = cand_visible.groupby(['id_election', 'bloc']).agg(
    voix=('voix', 'sum')
).reset_index()
total_voix = cand_visible.groupby('id_election')['voix'].sum().reset_index().rename(columns={'voix': 'total_voix'})
bloc_national = bloc_national.merge(total_voix, on='id_election')
bloc_national['pct'] = (bloc_national['voix'] / bloc_national['total_voix'] * 100).round(2)

# === 3. Votes by nuance detail (national) ===
print("Computing votes by nuance...")
nuance_national = cand_visible.groupby(['id_election', 'nuance_label']).agg(
    voix=('voix', 'sum')
).reset_index()
nuance_national = nuance_national.merge(total_voix, on='id_election')
nuance_national['pct'] = (nuance_national['voix'] / nuance_national['total_voix'] * 100).round(2)

# === 4. Votes by bloc per department ===
print("Computing votes by bloc per department...")
bloc_dept = cand_visible.groupby(['id_election', 'code_departement', 'bloc']).agg(
    voix=('voix', 'sum')
).reset_index()
total_dept = cand_visible.groupby(['id_election', 'code_departement'])['voix'].sum().reset_index().rename(columns={'voix': 'total_voix'})
bloc_dept = bloc_dept.merge(total_dept, on=['id_election', 'code_departement'])
bloc_dept['pct'] = (bloc_dept['voix'] / bloc_dept['total_voix'] * 100).round(2)

# === 5. Participation by department - pivot for comparison ===
print("Building comparison datasets...")
part_2020 = participation[participation['id_election'] == '2020_muni_t1'][['code_departement', 'taux_participation', 'inscrits', 'votants']].rename(
    columns={'taux_participation': 'participation_2020', 'inscrits': 'inscrits_2020', 'votants': 'votants_2020'})
part_2026 = participation[participation['id_election'] == '2026_muni_t1'][['code_departement', 'taux_participation', 'inscrits', 'votants']].rename(
    columns={'taux_participation': 'participation_2026', 'inscrits': 'inscrits_2026', 'votants': 'votants_2026'})
part_compare = part_2020.merge(part_2026, on='code_departement', how='outer')
part_compare['evolution'] = (part_compare['participation_2026'] - part_compare['participation_2020']).round(2)

# Department names
dept_names = gen_muni[['code_departement', 'libelle_departement']].drop_duplicates().set_index('code_departement')['libelle_departement'].to_dict()

# === 6. Ville gagnante par nuance (liste arrivée en tête dans chaque commune) ===
print("Computing winning nuance per commune...")
# Aggregate votes at commune level per list/nuance
commune_votes = cand_muni.groupby(['id_election', 'code_commune', 'nuance_label', 'bloc']).agg(
    voix=('voix', 'sum')
).reset_index()
# Keep the winning nuance per commune (max votes)
idx_max = commune_votes.groupby(['id_election', 'code_commune'])['voix'].idxmax()
winners = commune_votes.loc[idx_max]

# Count cities won by nuance
villes_nuance = winners.groupby(['id_election', 'nuance_label']).size().reset_index(name='nb_villes')
total_villes = winners.groupby('id_election').size().reset_index(name='total_villes')
villes_nuance = villes_nuance.merge(total_villes, on='id_election')
villes_nuance['pct_villes'] = (villes_nuance['nb_villes'] / villes_nuance['total_villes'] * 100).round(2)

# Count cities won by bloc
villes_bloc = winners.groupby(['id_election', 'bloc']).size().reset_index(name='nb_villes')
villes_bloc = villes_bloc.merge(total_villes, on='id_election')
villes_bloc['pct_villes'] = (villes_bloc['nb_villes'] / villes_bloc['total_villes'] * 100).round(2)

# === 7. Grandes villes (>20k inscrits) - nuance gagnante avec nom ===
print("Computing grandes villes winners...")
commune_inscrits = gen_muni.groupby(['id_election', 'code_commune', 'libelle_commune']).agg(
    inscrits=('inscrits', 'sum')
).reset_index()

# Identify grandes villes: >20k in EITHER election
ci_max = commune_inscrits.groupby('code_commune')['inscrits'].max().reset_index()
grandes_codes = set(ci_max[ci_max['inscrits'] > 20000]['code_commune'])

grandes_villes_list = []
for election in ['2020_muni_t1', '2026_muni_t1']:
    ci = commune_inscrits[commune_inscrits['id_election'] == election]
    grandes = ci[ci['code_commune'].isin(grandes_codes)]
    w = winners[winners['id_election'] == election]
    merged = grandes.merge(w[['id_election', 'code_commune', 'nuance_label', 'bloc']], on=['id_election', 'code_commune'])
    grandes_villes_list.append(merged)

gv = pd.concat(grandes_villes_list)

# Pivot for comparison
gv_2020 = gv[gv['id_election'] == '2020_muni_t1'][['code_commune', 'libelle_commune', 'inscrits', 'nuance_label', 'bloc']].rename(
    columns={'nuance_label': 'nuance_2020', 'bloc': 'bloc_2020', 'inscrits': 'inscrits_2020'})
gv_2026 = gv[gv['id_election'] == '2026_muni_t1'][['code_commune', 'libelle_commune', 'inscrits', 'nuance_label', 'bloc']].rename(
    columns={'nuance_label': 'nuance_2026', 'bloc': 'bloc_2026', 'inscrits': 'inscrits_2026'})
gv_compare = gv_2020.merge(gv_2026, on='code_commune', how='outer', suffixes=('', '_2026'))
gv_compare['libelle_commune'] = gv_compare['libelle_commune'].fillna(gv_compare['libelle_commune_2026'])
gv_compare['inscrits_2026'] = gv_compare['inscrits_2026'].fillna(gv_compare['inscrits_2020'])
gv_compare = gv_compare.drop(columns=['libelle_commune_2026'], errors='ignore')
gv_compare['bascule'] = gv_compare.apply(lambda r: r.get('bloc_2020','') != r.get('bloc_2026',''), axis=1)
gv_compare = gv_compare.sort_values('inscrits_2026', ascending=False, na_position='last')

# Count grandes villes by bloc
gv_bloc_2020 = gv[gv['id_election'] == '2020_muni_t1'].groupby('bloc').size().reset_index(name='nb_villes')
gv_bloc_2026 = gv[gv['id_election'] == '2026_muni_t1'].groupby('bloc').size().reset_index(name='nb_villes')

# === 8. Ecart nuances par taille de ville ===
print("Computing nuance evolution by city size...")
commune_inscrits_all = gen_muni.groupby(['id_election', 'code_commune']).agg(inscrits=('inscrits', 'sum')).reset_index()
winners_with_size = winners.merge(commune_inscrits_all, on=['id_election', 'code_commune'])

bins = [1000, 5000, 20000, float('inf')]
size_labels = ['1k - 5k', '5k - 20k', '> 20k']
winners_with_size['taille'] = pd.cut(winners_with_size['inscrits'], bins=bins, labels=size_labels)

ecart_by_size = {}
for cat in size_labels:
    sub = winners_with_size[winners_with_size['taille'] == cat]
    counts = sub.groupby(['id_election', 'nuance_label']).size().reset_index(name='nb')
    totals_cat = sub.groupby('id_election').size().reset_index(name='total')
    counts = counts.merge(totals_cat, on='id_election')
    counts['pct'] = (counts['nb'] / counts['total'] * 100).round(2)

    r20 = counts[counts['id_election']=='2020_muni_t1'][['nuance_label', 'pct', 'nb']].rename(columns={'pct':'pct_2020', 'nb':'nb_2020'})
    r26 = counts[counts['id_election']=='2026_muni_t1'][['nuance_label', 'pct', 'nb']].rename(columns={'pct':'pct_2026', 'nb':'nb_2026'})
    comp = r20.merge(r26, on='nuance_label', how='outer').fillna(0)
    comp['ecart'] = (comp['pct_2026'] - comp['pct_2020']).round(2)
    comp = comp.sort_values('ecart', key=abs, ascending=False)
    ecart_by_size[cat] = comp.head(12).to_dict('records')

# === 9. Presence vs performance par nuance ===
print("Computing presence vs performance...")
# Nombre de communes où chaque nuance fait > 10% des exprimés
exprimes_commune_early = gen_muni.groupby(['id_election', 'code_commune'])['exprimes'].sum().reset_index()
voix_liste_early = cand_muni.groupby(['id_election', 'code_commune', 'nuance_label']).agg(voix=('voix', 'sum')).reset_index()
voix_liste_early = voix_liste_early.merge(exprimes_commune_early, on=['id_election', 'code_commune'])
voix_liste_early['pct_exprimes'] = voix_liste_early['voix'] / voix_liste_early['exprimes'] * 100
listes_above10 = voix_liste_early[voix_liste_early['pct_exprimes'] >= 10]
presence = listes_above10.groupby(['id_election', 'nuance_label'])['code_commune'].nunique().reset_index(name='nb_communes_presente')
# Voix totales par nuance
voix_nuance = cand_muni.groupby(['id_election', 'nuance_label'])['voix'].sum().reset_index()
total_voix_all = cand_muni.groupby('id_election')['voix'].sum().reset_index().rename(columns={'voix': 'total_voix'})
voix_nuance = voix_nuance.merge(total_voix_all, on='id_election')
voix_nuance['pct_voix'] = (voix_nuance['voix'] / voix_nuance['total_voix'] * 100).round(2)
# Communes en tête
en_tete = winners.groupby(['id_election', 'nuance_label']).size().reset_index(name='nb_en_tete')
# Merge all
bubble = presence.merge(voix_nuance[['id_election', 'nuance_label', 'pct_voix', 'voix']], on=['id_election', 'nuance_label'], how='left')
bubble = bubble.merge(en_tete, on=['id_election', 'nuance_label'], how='left')
bubble['nb_en_tete'] = bubble['nb_en_tete'].fillna(0).astype(int)
bubble['bloc'] = bubble['nuance_label'].map(BLOC_LARGE).fillna('Divers')

# === 10. Bascules gauche/droite entre 2020 et 2026 ===
print("Computing bascules gauche/droite...")
w2020 = winners[winners['id_election'] == '2020_muni_t1'][['code_commune', 'nuance_label', 'bloc']].rename(
    columns={'nuance_label': 'nuance_2020', 'bloc': 'bloc_2020'})
w2026 = winners[winners['id_election'] == '2026_muni_t1'][['code_commune', 'nuance_label', 'bloc']].rename(
    columns={'nuance_label': 'nuance_2026', 'bloc': 'bloc_2026'})
bascules_df = w2020.merge(w2026, on='code_commune', how='inner')
bascules_df['bascule'] = bascules_df['bloc_2020'] + ' -> ' + bascules_df['bloc_2026']
bascules_df = bascules_df[bascules_df['bloc_2020'] != bascules_df['bloc_2026']]

# Add commune names and inscrits
commune_info = gen_muni[gen_muni['id_election'] == '2026_muni_t1'].groupby(['code_commune', 'libelle_commune']).agg(
    inscrits=('inscrits', 'sum')).reset_index()
bascules_df = bascules_df.merge(commune_info, on='code_commune', how='left')

# Count bascules by type
bascule_counts = bascules_df.groupby(['bloc_2020', 'bloc_2026']).size().reset_index(name='nb')
bascule_counts['bascule'] = bascule_counts['bloc_2020'] + ' -> ' + bascule_counts['bloc_2026']
bascule_counts = bascule_counts.sort_values('nb', ascending=False)

# Top bascules (grandes villes)
top_bascules = bascules_df[bascules_df['inscrits'] > 5000].sort_values('inscrits', ascending=False)

# === 11. Listes par seuil de score ===
print("Computing score thresholds...")
# Aggregate voix per commune+list (nuance+no_panneau)
exprimes_commune = gen_muni.groupby(['id_election', 'code_commune'])['exprimes'].sum().reset_index()
voix_liste = cand_muni.groupby(['id_election', 'code_commune', 'nuance_label', 'bloc']).agg(
    voix=('voix', 'sum')).reset_index()
voix_liste = voix_liste.merge(exprimes_commune, on=['id_election', 'code_commune'])
voix_liste['pct_exprimes'] = voix_liste['voix'] / voix_liste['exprimes'] * 100

tranches = [(50, 100, '> 50%'), (40, 50, '40-50%'), (30, 40, '30-40%'), (20, 30, '20-30%')]
threshold_data = {}
for election in ['2020_muni_t1', '2026_muni_t1']:
    year = election[:4]
    sub = voix_liste[voix_liste['id_election'] == election]
    threshold_data[year] = {}
    for lo, hi, label in tranches:
        in_range = sub[(sub['pct_exprimes'] >= lo) & (sub['pct_exprimes'] < hi)]
        counts = in_range.groupby('nuance_label').size().reset_index(name='nb')
        counts = counts.sort_values('nb', ascending=False)
        threshold_data[year][label] = counts.to_dict('records')
threshold_labels = [t[2] for t in tranches]

# === 12. Plus gros gains par parti autonome ===
print("Computing top gains per party...")
PARTIS_AUTONOMES = ['La France insoumise', 'PCF', 'PS', 'Écologistes', 'Renaissance', 'MoDem',
                    'Les Républicains', 'Rassemblement National', 'Reconquête', 'UDI', 'Horizons']

# pct per commune per nuance (commune-level)
vl20 = voix_liste[voix_liste['id_election'] == '2020_muni_t1'][['code_commune', 'nuance_label', 'pct_exprimes']].rename(
    columns={'pct_exprimes': 'pct_2020'})
vl26 = voix_liste[voix_liste['id_election'] == '2026_muni_t1'][['code_commune', 'nuance_label', 'pct_exprimes']].rename(
    columns={'pct_exprimes': 'pct_2026'})
evol_commune = vl20.merge(vl26, on=['code_commune', 'nuance_label'], how='inner')
evol_commune['gain'] = (evol_commune['pct_2026'] - evol_commune['pct_2020']).round(2)

# Add commune info
evol_commune = evol_commune.merge(commune_info, on='code_commune', how='left')

gains_par_parti = {}
for parti in PARTIS_AUTONOMES:
    sub = evol_commune[(evol_commune['nuance_label'] == parti) & (evol_commune['inscrits'] > 5000)]
    if len(sub) == 0:
        sub = evol_commune[evol_commune['nuance_label'] == parti]
    top = sub.sort_values('gain', ascending=False).head(10)
    if len(top) > 0:
        gains_par_parti[parti] = top[['libelle_commune', 'inscrits', 'pct_2020', 'pct_2026', 'gain']].fillna('').to_dict('records')

# === 13. Score de percée ===
print("Computing percée score...")

HIDDEN_NUANCES = {'Divers', 'Sans étiquette', 'Non classé', 'Gilets jaunes', 'Animaliste', 'Régionalistes'}
ALL_NUANCES = [n for n in sorted(set(cand_muni['nuance_label'].unique())) if n not in HIDDEN_NUANCES]

import numpy as np
metrics = ['multiplicateur', 'evol_pct', 'mediane_nette', 'croissance_presence', 'ratio_gain_perte', 'croissance_listes']
metric_labels = ['Multiplicateur\nde voix', 'Evolution\n% national', 'Mediane\nnette', 'Croissance\npresence', 'Ratio\ngain/perte', 'Listes\n>20%']
neutrals = {'multiplicateur': 1, 'evol_pct': 0, 'mediane_nette': 0, 'croissance_presence': 0, 'ratio_gain_perte': 50, 'croissance_listes': 0}

def compute_percee(partis_list):
    data = []
    for parti in partis_list:
        row = {'parti': parti}
        v20 = cand_muni[(cand_muni['id_election'] == '2020_muni_t1') & (cand_muni['nuance_label'] == parti)]['voix'].sum()
        v26 = cand_muni[(cand_muni['id_election'] == '2026_muni_t1') & (cand_muni['nuance_label'] == parti)]['voix'].sum()
        row['voix_2020'] = int(v20)
        row['voix_2026'] = int(v26)
        row['multiplicateur'] = round(v26 / v20, 2) if v20 > 0 else 0
        pct20 = nuance_national[(nuance_national['id_election'] == '2020_muni_t1') & (nuance_national['nuance_label'] == parti)]
        pct26 = nuance_national[(nuance_national['id_election'] == '2026_muni_t1') & (nuance_national['nuance_label'] == parti)]
        p20 = float(pct20['pct'].iloc[0]) if len(pct20) > 0 else 0
        p26 = float(pct26['pct'].iloc[0]) if len(pct26) > 0 else 0
        row['pct_2020'] = p20
        row['pct_2026'] = p26
        row['evol_pct'] = round(p26 - p20, 2)
        parti_evol_all = evol_commune[evol_commune['nuance_label'] == parti]
        all_changes = parti_evol_all['gain'].tolist()
        all_changes_sorted = sorted(all_changes)
        raw_mediane = all_changes_sorted[len(all_changes_sorted) // 2] if all_changes_sorted else 0
        nb_comparable = len(all_changes)
        fiabilite = min(nb_comparable / 20, 1.0)
        row['mediane_nette'] = round(raw_mediane * fiabilite, 2)
        row['nb_comparable'] = nb_comparable
        nb_gain = len([g for g in all_changes if g > 0])
        nb_perte = len([g for g in all_changes if g < 0])
        row['nb_communes_gain'] = nb_gain
        row['nb_communes_perte'] = nb_perte
        row['ratio_gain_perte'] = round(nb_gain / (nb_gain + nb_perte) * 100, 1) if (nb_gain + nb_perte) > 0 else 50
        gains_only = sorted([g for g in all_changes if g > 0], reverse=True)
        row['mediane_gain'] = round(gains_only[len(gains_only) // 2], 2) if gains_only else 0
        pres20 = int(cand_muni[(cand_muni['id_election'] == '2020_muni_t1') & (cand_muni['nuance_label'] == parti)]['code_commune'].nunique())
        pres26 = int(cand_muni[(cand_muni['id_election'] == '2026_muni_t1') & (cand_muni['nuance_label'] == parti)]['code_commune'].nunique())
        row['presence_2020'] = pres20
        row['presence_2026'] = pres26
        row['croissance_presence'] = round((pres26 - pres20) / pres20 * 100, 1) if pres20 > 0 else (100 if pres26 > 0 else 0)
        vl_parti = voix_liste[voix_liste['nuance_label'] == parti]
        nb_listes_20 = int((vl_parti[vl_parti['id_election'] == '2020_muni_t1']['pct_exprimes'] >= 20).sum())
        nb_listes_26 = int((vl_parti[vl_parti['id_election'] == '2026_muni_t1']['pct_exprimes'] >= 20).sum())
        row['nb_listes_2020'] = nb_listes_20
        row['nb_listes_2026'] = nb_listes_26
        row['croissance_listes'] = round((nb_listes_26 - nb_listes_20) / nb_listes_20 * 100, 1) if nb_listes_20 > 0 else (100 if nb_listes_26 > 0 else 0)
        data.append(row)
    # Normalize
    for m in metrics:
        vals = [r[m] for r in data]
        neutral = neutrals[m]
        pos_max = max(max(vals) - neutral, 0.001)
        neg_max = max(neutral - min(vals), 0.001)
        for r in data:
            v = r[m] - neutral
            r[f'{m}_norm'] = round(v / pos_max * 100, 1) if v >= 0 else round(v / neg_max * 100, 1)
    for r in data:
        r['score_percee'] = round(sum(r[f'{m}_norm'] for m in metrics) / len(metrics), 1)
    data.sort(key=lambda r: r['score_percee'], reverse=True)
    return data

percee_data = compute_percee(PARTIS_AUTONOMES)
percee_all = compute_percee(ALL_NUANCES)

# === Build JSON output ===
print("Building JSON...")

data = {
    'national_participation': {
        '2020': nat_participation[nat_participation['id_election'] == '2020_muni_t1'].iloc[0][['inscrits', 'votants', 'abstentions', 'blancs', 'exprimes', 'taux_participation']].to_dict(),
        '2026': nat_participation[nat_participation['id_election'] == '2026_muni_t1'].iloc[0][['inscrits', 'votants', 'abstentions', 'blancs', 'exprimes', 'taux_participation']].to_dict(),
    },
    'bloc_national': {
        '2020': bloc_national[bloc_national['id_election'] == '2020_muni_t1'][['bloc', 'voix', 'pct']].to_dict('records'),
        '2026': bloc_national[bloc_national['id_election'] == '2026_muni_t1'][['bloc', 'voix', 'pct']].to_dict('records'),
    },
    'nuance_national': {
        '2020': nuance_national[nuance_national['id_election'] == '2020_muni_t1'][['nuance_label', 'voix', 'pct']].sort_values('pct', ascending=False).to_dict('records'),
        '2026': nuance_national[nuance_national['id_election'] == '2026_muni_t1'][['nuance_label', 'voix', 'pct']].sort_values('pct', ascending=False).to_dict('records'),
    },
    'participation_departement': part_compare.fillna(0).to_dict('records'),
    'dept_names': dept_names,
    'bloc_colors': BLOC_COLORS,
    'nuance_colors': NUANCE_COLORS,
    'villes_nuance': {
        '2020': villes_nuance[villes_nuance['id_election'] == '2020_muni_t1'][['nuance_label', 'nb_villes', 'pct_villes']].sort_values('pct_villes', ascending=False).to_dict('records'),
        '2026': villes_nuance[villes_nuance['id_election'] == '2026_muni_t1'][['nuance_label', 'nb_villes', 'pct_villes']].sort_values('pct_villes', ascending=False).to_dict('records'),
    },
    'villes_bloc': {
        '2020': villes_bloc[villes_bloc['id_election'] == '2020_muni_t1'][['bloc', 'nb_villes', 'pct_villes']].to_dict('records'),
        '2026': villes_bloc[villes_bloc['id_election'] == '2026_muni_t1'][['bloc', 'nb_villes', 'pct_villes']].to_dict('records'),
    },
    'grandes_villes': gv_compare.fillna('').to_dict('records'),
    'grandes_villes_bloc': {
        '2020': gv_bloc_2020.to_dict('records'),
        '2026': gv_bloc_2026.to_dict('records'),
    },
    'ecart_par_taille': ecart_by_size,
    'size_labels': size_labels,
    'bubble': {
        '2020': bubble[bubble['id_election'] == '2020_muni_t1'][['nuance_label', 'bloc', 'nb_communes_presente', 'pct_voix', 'voix', 'nb_en_tete']].to_dict('records'),
        '2026': bubble[bubble['id_election'] == '2026_muni_t1'][['nuance_label', 'bloc', 'nb_communes_presente', 'pct_voix', 'voix', 'nb_en_tete']].to_dict('records'),
    },
    'threshold_data': threshold_data,
    'threshold_labels': threshold_labels,
    'gains_par_parti': gains_par_parti,
    'percee': percee_data,
    'percee_all': percee_all,
    'percee_metrics': metrics,
    'percee_metric_labels': metric_labels,
    'bascule_counts': bascule_counts[['bascule', 'bloc_2020', 'bloc_2026', 'nb']].to_dict('records'),
    'top_bascules': top_bascules[['code_commune', 'libelle_commune', 'inscrits', 'nuance_2020', 'bloc_2020', 'nuance_2026', 'bloc_2026']].fillna('').head(80).to_dict('records'),
    'bloc_order': ['Extrême gauche', 'Gauche', 'Centre / Majorité', 'Droite', 'Extrême droite', 'Divers', 'Sans étiquette'],
}

# Convert numpy types
def convert(obj):
    import numpy as np
    if isinstance(obj, (np.integer,)): return int(obj)
    if isinstance(obj, (np.floating,)): return float(obj)
    if isinstance(obj, dict): return {k: convert(v) for k, v in obj.items()}
    if isinstance(obj, list): return [convert(v) for v in obj]
    return obj

data = convert(data)

with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Done! data.json written.")
print(f"National participation 2020: {data['national_participation']['2020']['taux_participation']}%")
print(f"National participation 2026: {data['national_participation']['2026']['taux_participation']}%")
