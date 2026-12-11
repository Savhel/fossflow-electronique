# FossFLOW électronique

FossFLOW auto-hébergé avec un pack de 425 icônes isométriques pour l'électronique, l'électricité, les réseaux, l'informatique, l'IA, le DevOps, la cybersécurité, le trafic routier et la vidéosurveillance, dessinées dans le style des icônes d'origine (contour sombre, trois faces ombrées, ombre portée).

## Lancer

```bash
docker compose up -d --build
```

Puis ouvrir http://localhost:8080. Le premier build prend quelques minutes (clonage de FossFLOW, installation npm, compilation).

Les diagrammes enregistrés côté serveur vont dans `./diagrammes/`. Pour changer le port : `PORT=9000 docker compose up -d`.

Pour protéger l'accès par mot de passe (utile si la machine est joignable depuis le réseau), définir `HTTP_AUTH_USER` et `HTTP_AUTH_PASSWORD` dans un fichier `.env` à côté de `compose.yml`. Par défaut le port n'écoute que sur `127.0.0.1`.

## Les icônes

Dans la barre de gauche de l'éditeur, les icônes sont rangées par catégorie :

| Catégorie | Exemples |
|---|---|
| Électronique · Passifs | résistances, condensateurs, bobines, quartz, fusibles, relais |
| Électronique · Semi-conducteurs | diodes, LED, transistors, MOSFET, régulateurs, circuits DIP, microcontrôleurs |
| Électronique · Cartes | Arduino Uno/Nano/Mega, ESP32, ESP8266, Raspberry Pi et Pico, STM32, plaques d'essai, FPGA |
| Électronique · Modules | relais, drivers moteur, convertisseurs, chargeurs, LoRa, GSM, GPS, CAN, RTC, SD |
| Électronique · Capteurs | température, humidité, distance, mouvement, gaz, courant, RFID, caméra |
| Électronique · Affichage et IHM | LCD, OLED, TFT, matrice LED, rubans, 7 segments, e-paper, buzzer |
| Électronique · Connectique et boîtiers | borniers, barrettes, Dupont, USB, RJ45, XT60, jacks, boîtiers |
| Énergie | piles, accus, LiPo, batteries, panneau solaire, éolienne, alimentations (dont labo), onduleurs |
| Électrique · Installation | disjoncteurs, différentiel, contacteurs, tableau, armoire, prises, câbles, automate, borne VE |
| Actionneurs | moteurs DC, servo, pas-à-pas, brushless, ventilateur, pompe, électrovanne, vérin |
| Mesure et atelier | multimètre, oscilloscope, générateur de fonctions, analyseur logique, fer et station de soudage, imprimante 3D |
| Réseau et télécoms | routeurs (Wi-Fi, 4G), switchs 24/48 ports, points d'accès, box, pare-feu, baie, brassage, fibre, SFP, PoE, antenne relais, parabole, satellite, Internet, NAS |
| Salle informatique et serveurs | baies et rangées de baies, serveurs 1U/2U/tour/lames, stockage, climatisation, KVM, postes, écrans, disques, SSD, bandes LTO, faux plancher, chemins de câbles |
| IA, ML et Deep Learning | GPU, serveur et cluster GPU, puce IA, réseaux de neurones (dense, convolutif, transformer), LLM, jeux de données, base vectorielle, agents, graphe de connaissances |
| Logiciel et architecture | bases SQL/NoSQL, entrepôt, cache, serveur web, passerelle API, microservices, serverless, files et bus d'événements, applications, code, logs, stockage objet, utilisateurs |
| DevOps et MLOps | pipelines CI/CD et ML, dépôt Git, artefact, conteneur, orchestrateur, registres, IaC, supervision, alertes, tests, bleu/vert, feature flag, suivi d'expériences, registre de modèles, feature store, inférence, dérive |
| Cybersécurité | bouclier, cadenas, clé, certificat, coffre à secrets, pare-feu, IDS/IPS, SOC, virus, attaquant, hameçonnage, MFA, VPN, sauvegarde, scan de vulnérabilités, honeypot, clé FIDO |
| Trafic, routes et véhicules | tuiles de route (droite, carrefours, rond-point, virage, autoroute, parking, passage piéton), feux, panneaux, PMV, radar, armoire de feux, boucle de détection, barrière, voitures, bus, camion, tram, deux-roues, drone |
| Caméras et sûreté | caméras bullet, dôme, PTZ, 360°, thermique, LAPI, sur mât, solaire 4G, NVR, mur d'images, poste de supervision, interphone, badge, biométrie, tourniquet, détecteurs, centrale d'alarme |
| Bâtiments et sites | maison, immeuble de bureaux, usine, entrepôt, centre de données, hôpital, commerce, école |
| IoT et bâtiment connecté | capteur sans fil, passerelle, thermostat, prise et serrure connectées, station météo, traceur GPS, balise BLE, enceinte, ampoule, compteur d'eau |

`pack/galerie.html` montre toutes les icônes sur leur tuile, sans lancer FossFLOW.

## Les autres packs (AWS, Azure, Google Cloud, Kubernetes)

Ils sont toujours présents. FossFLOW les charge à la demande : menu ☰ → **Settings** → onglet **Icon Pack Management**, puis cocher les packs voulus. Le choix est gardé dans le navigateur. Le pack de base Isoflow et le pack électronique sont toujours chargés.

## Modifier ou ajouter une icône

Les icônes sont générées par du code Python, pas dessinées à la main :

- `generateur/iso.py` : moteur de dessin isométrique (boîtes, cylindres, textes, fils, ombre) ;
- `generateur/pieces.py` : pièces réutilisables (cartes, broches, boîtiers DIP, borniers…) ;
- `generateur/icones.py` : le catalogue, une fonction par icône ;
- `generateur/build.py` : produit `pack/svg/*.svg`, `pack/electronique.json`, `pack/electronique.ts` et la galerie.

Exemple d'icône :

```python
@icone(ATELIER, 'mon-appareil', 'Mon appareil', mag=1.2)
def _(s):
    s.box(-20, -12, 0, 40, 24, 18, '#455A64')        # x, y, z, largeur, profondeur, hauteur, couleur
    s.text('y', (0, 12, 9), '12.0V', 5, '#69F0AE')   # texte sur la face avant
```

`mag` agrandit l'icône sur la tuile (utile pour les petits composants). Après modification :

```bash
python3 generateur/build.py
docker compose up -d --build
```

Le script signale les icônes qui débordent de leur cadre et refuse les identifiants en double.

Les identifiants (`elec-…`) sont enregistrés dans les diagrammes : ne pas renommer une icône déjà utilisée.

## Importer le pack dans une autre instance FossFLOW

`pack/electronique.json` contient les mêmes icônes au format isopack (`id`, `name`, `icons[]` avec SVG en data URI). Il peut servir à une autre installation de FossFLOW ou d'isoflow.

## Origine

- FossFLOW : https://github.com/Abrar74774/FossFLOW (MIT), figé sur le commit `fe54c3b` dans le `Dockerfile` (argument `FOSSFLOW_REF`).
- Le build ajoute le pack aux icônes de base dans `App.tsx` et `EditorPage.tsx`, et s'arrête avec un message clair si le code amont a changé.
