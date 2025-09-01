# 🎨 Blue Custom Theme for Odoo 17

**Transformez l'interface d'Odoo du violet au bleu en un clic !**

[![Odoo Version](https://img.shields.io/badge/Odoo-17.0-blue.svg)](https://github.com/odoo/odoo/tree/17.0)
[![License](https://img.shields.io/badge/License-LGPL--3-blue.svg)](https://www.gnu.org/licenses/lgpl-3.0)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-green.svg)](https://github.com)

## 📋 Description

Ce module remplace **complètement** la couleur violette par défaut d'Odoo (`#71639e`) par un **bleu professionnel** (`#1667c6`) dans toute l'interface.

### ✨ Avant / Après

| Avant (Violet) | Après (Bleu) |
|:--------------:|:------------:|
| ![Purple Theme](https://via.placeholder.com/200x100/71639e/white?text=Violet+%2371639e) | ![Blue Theme](https://via.placeholder.com/200x100/1667c6/white?text=Bleu+%231667c6) |

## 🎯 Fonctionnalités

### 🔄 Transformation Complète
- ✅ **Boutons primaires** : Tous les boutons principaux en bleu
- ✅ **Liens et actions** : Navigation et liens interactifs
- ✅ **Formulaires** : Focus des champs et validation
- ✅ **Barres de progression** : Indicateurs visuels
- ✅ **Kanban** : Colonnes et cartes en surbrillance
- ✅ **Icônes et switches** : Éléments interactifs
- ✅ **Graphiques** : Charts et éléments de données
- ✅ **Navigation** : Menu et onglets actifs

### 🎨 Palette de Couleurs
- **Primaire** : `#1667c6` (Bleu principal)
- **Hover** : `#1359ab` (Bleu foncé - darken 10%)
- **Light** : `#4d8fd1` (Bleu clair - lighten 15%)
- **Success** : `#27ae60` (Vert harmonieux)
- **Warning** : `#f39c12` (Orange complémentaire)
- **Danger** : `#dc3545` (Rouge inchangé)

## 📦 Installation

### Prérequis
- Odoo 17.0+
- Accès aux modules personnalisés
- Droits administrateur

### 🚀 Installation Rapide

1. **Copier le module**
   ```bash
   cp -r theme_blue_custom /path/to/odoo/custom-addons/
   ```

2. **Redémarrer Odoo avec les addons personnalisés**
   ```bash
   odoo-bin --addons-path=addons,custom-addons --database=odoo17db --dev=reload
   ```

3. **Installer le module**
   - Aller dans **Apps** 
   - Supprimer le filtre "Apps"
   - Rechercher "**Blue Custom Theme**"
   - Cliquer sur **Installer**

4. **Vider le cache navigateur**
   - Ctrl+F5 ou Ctrl+Shift+R
   - Ou vider le cache manuellement

### 📋 Installation Détaillée

#### Étape 1 : Placement du Module
```bash
# Structure recommandée
/path/to/odoo/
├── addons/                    # Modules Odoo officiels
├── custom-addons/            # Vos modules personnalisés
│   └── theme_blue_custom/    # 👈 Placer le module ici
└── odoo-bin
```

#### Étape 2 : Configuration Odoo
Ajoutez le chemin des addons personnalisés :

**Option A : Ligne de commande**
```bash
python3 odoo-bin \\
  --addons-path=addons,custom-addons \\
  --database=ma_base_de_donnees
```

**Option B : Fichier de configuration**
```ini
# odoo.conf
[options]
addons_path = addons,custom-addons
```

#### Étape 3 : Activation
1. Redémarrer le serveur Odoo
2. Se connecter en tant qu'administrateur
3. Aller dans **Apps** → Supprimer les filtres
4. Rechercher "Blue Custom Theme"
5. Cliquer sur **Installer**

## 🛠️ Utilisation

### Activation Immédiate
Une fois installé, le thème s'applique **automatiquement** à toute l'interface. Aucune configuration supplémentaire n'est nécessaire.

### Vérification du Thème
Vérifiez que la transformation a réussi :
- [ ] Boutons "Créer" et "Sauvegarder" sont bleus
- [ ] Focus des champs de formulaire en bleu
- [ ] Liens de navigation en bleu
- [ ] Barres de progression bleues
- [ ] Aucun élément violet visible

## 🎨 Personnalisation

### Modifier la Couleur Principale

Pour changer le bleu par une autre couleur :

1. **Éditer les variables** dans `static/src/scss/variables.scss` :
```scss
$blue-primary: #votre-couleur; // Remplacer #1667c6
```

2. **Redémarrer Odoo** et **vider le cache**

### Ajouter des Couleurs Personnalisées

Exemple pour ajouter un thème vert :
```scss
// Dans variables.scss
$green-primary: #27ae60;
$o-brand-primary: $green-primary !default;
```

### Créer des Variantes

Le module est structuré pour faciliter la création de variantes :
- `variables.scss` : Couleurs principales
- `components/interactive.scss` : Boutons et liens
- `components/forms.scss` : Formulaires
- `components/interface.scss` : Éléments visuels

## 🔧 Troubleshooting

### Problèmes Courants

#### Le thème ne s'applique pas
**Causes possibles :**
- Module non installé correctement
- Cache navigateur pas vidé
- Conflit avec un autre thème

**Solutions :**
```bash
# 1. Vérifier l'installation
python3 odoo-bin shell -d ma_base
>>> self.env['ir.module.module'].search([('name', '=', 'theme_blue_custom')])

# 2. Forcer la recompilation des assets
# Interface Odoo → Paramètres → Technique → Interface utilisateur → Vues
# Rechercher "web.assets_backend" et vider le cache
```

#### Éléments restent violets
**Solution :**
1. Vider complètement le cache navigateur
2. Mode privé/incognito pour tester
3. Vérifier les outils développeur pour conflits CSS

#### Performance dégradée
**Optimisation :**
- Le module ajoute peu d'overhead
- Vérifier qu'aucun autre thème conflictuel n'est installé

### Désinstallation
```bash
# Via interface Odoo
Apps → Blue Custom Theme → Désinstaller

# Puis redémarrer Odoo
```

## 📁 Structure du Module

```
theme_blue_custom/
├── README.md                              # Ce fichier
├── __init__.py                           # Package Python
├── __manifest__.py                       # Configuration module
├── views/
│   └── assets.xml                        # Déclaration des assets
└── static/src/scss/
    ├── theme.scss                        # Fichier principal
    ├── variables.scss                    # Variables de couleurs
    └── components/
        ├── interactive.scss              # Boutons, liens
        ├── forms.scss                    # Formulaires
        └── interface.scss                # Interface visuelle
```

## 🤝 Contribution

### Signaler un Bug
Ouvrez une issue avec :
- Version d'Odoo
- Navigateur utilisé
- Description du problème
- Capture d'écran si possible

### Proposer une Amélioration
1. Fork le projet
2. Créer une branche feature
3. Commit vos changements
4. Push et créer une Pull Request

## 📄 License

Ce module est distribué sous licence **LGPL-3**, compatible avec la licence d'Odoo.

## 🆘 Support

- **Documentation** : Ce README
- **Issues** : GitHub Issues
- **Email** : support@votreentreprise.com

## 📚 Ressources Utiles

- [Documentation Odoo 17](https://www.odoo.com/documentation/17.0/)
- [Guide développement modules](https://www.odoo.com/documentation/17.0/developer.html)
- [SCSS Documentation](https://sass-lang.com/documentation)

---

**Développé avec ❤️ pour la communauté Odoo**

*Transformez votre interface Odoo en quelques clics !*