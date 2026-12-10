#!/usr/bin/env python3
"""Génère sitemap.xml à partir des fichiers réellement publiés.

Règles, dans cet ordre :
  · toute page HTML dont le <head> porte noindex est EXCLUE ;
  · les dossiers d'administration le sont aussi ;
  · une page qui redirige (meta refresh) est exclue : elle n'a pas de contenu ;
  · une page dont le canonical désigne une AUTRE adresse est exclue : c'est un
    doublon, et un sitemap ne doit contenir que des adresses canoniques ;
  · le dernier <mod time> vient de git, pas de la date du jour — une date qui
    change à chaque exécution apprend aux moteurs que tout le site bouge sans
    arrêt, et finit par ne plus être crue.
"""
import os, re, subprocess, sys, datetime

# le script vit DANS le dossier publié : la racine du site est son propre dossier
RACINE = os.path.dirname(os.path.abspath(__file__))
DOMAINE = 'https://montherik.com'
EXCLU_NOMS = {'admin.html', 'modifier.html'}
EXCLU_DOSSIERS = {'_redirections', 'lib', 'assets', '_archive', 'outils'}
EXCLU_PREFIXES = ('_', '.')
PRIORITE = {
    'index.html': '1.0',
    'pharmacaisse/index.html': '0.9', 'dd-spirity/index.html': '0.9', 'partenaires/index.html': '0.8',
    'dd-spirity/dd-spirity-terrain.html': '0.7',
    'pharmacaisse/gerer-les-peremptions.html': '0.7',
    'pharmacaisse/francs-et-dollars.html': '0.7',
    'pharmacaisse/sans-internet.html': '0.7',
    'pharmacaisse/remplacer-excel.html': '0.7',
    'pharmacaisse/logiciel-ou-cahier.html': '0.8',
    'faq.html': '0.8',
    'dd-spirity/cahier-appel-numerique.html': '0.7',
    'dd-spirity/registre-de-discipline.html': '0.7',
    'tiktok.html': '0.7',
    'liens.html': '0.8',
    'contact.html': '0.6',
}
FREQ = {'index.html': 'weekly'}

def date_git(chemin):
    try:
        r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', chemin],
                           cwd=RACINE, capture_output=True, text=True)
        d = r.stdout.strip()
        return d if re.match(r'\d{4}-\d{2}-\d{2}', d) else datetime.date.today().isoformat()
    except Exception:
        return datetime.date.today().isoformat()

exclus = []

def pages():
    for base, dossiers, fichiers in os.walk(RACINE):
        dossiers[:] = [d for d in dossiers if d not in EXCLU_DOSSIERS and not d.startswith(EXCLU_PREFIXES)]
        for n in sorted(fichiers):
            if not n.endswith('.html') or n in EXCLU_NOMS:
                continue
            chemin = os.path.relpath(os.path.join(base, n), RACINE).replace(os.sep, '/')
            if chemin == '404.html':
                continue
            rendu = open(os.path.join(base, n), encoding='utf-8', errors='replace').read()
            if re.search(r'name="robots"[^>]*noindex', rendu) or 'http-equiv="refresh"' in rendu:
                continue
            canon = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]*)"', rendu)
            if canon:
                attendu = canon.group(1).strip().rstrip('/')
                reel = (DOMAINE + '/' + ('' if chemin == 'index.html' else chemin)).rstrip('/')
                if chemin.endswith('/index.html'):
                    reel = (DOMAINE + '/' + chemin[:-len('index.html')]).rstrip('/')
                if attendu and attendu != reel:
                    exclus.append((chemin, attendu))
                    continue
            yield chemin

lignes = []
for chemin in sorted(pages()):
    url = DOMAINE + '/' + ('' if chemin == 'index.html' else chemin)
    if chemin.endswith('/index.html'):
        url = DOMAINE + '/' + chemin[:-len('index.html')]
    lignes.append(
        '  <url><loc>' + url + '</loc>'
        + '<lastmod>' + date_git(chemin) + '</lastmod>'
        + '<changefreq>' + FREQ.get(chemin, 'monthly') + '</changefreq>'
        + '<priority>' + PRIORITE.get(chemin, '0.5') + '</priority></url>')

contenu = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + '\n'.join(lignes) + '\n</urlset>\n')
open(os.path.join(RACINE, 'sitemap.xml'), 'w', encoding='utf-8').write(contenu)
print(f'{len(lignes)} URL inscrites dans sitemap.xml')
if exclus:
    print(f'{len(exclus)} page(s) écartée(s) comme doublon (leur canonical désigne une autre adresse) :')
    for c, a in exclus:
        print(f'   {c} → {a}')
for l in lignes:
    print('  ' + re.search(r'<loc>([^<]*)', l).group(1))
