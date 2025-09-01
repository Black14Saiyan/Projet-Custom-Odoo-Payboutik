# 🚀 Guide d'Installation et Setup - Blue Custom Theme

## 📋 Table des Matières
1. [Installation Rapide](#installation-rapide)
2. [Installation Détaillée](#installation-détaillée)
3. [Configuration Avancée](#configuration-avancée)
4. [Vérification](#vérification)
5. [Personnalisation](#personnalisation)
6. [Maintenance](#maintenance)

---

## 🏃‍♂️ Installation Rapide

### En 5 Minutes
```bash
# 1. Placer le module
cp -r theme_blue_custom /chemin/vers/odoo/custom-addons/

# 2. Redémarrer Odoo
python3 odoo-bin --addons-path=addons,custom-addons -d ma_base

# 3. Installer via interface
# Apps → Rechercher "Blue Custom Theme" → Installer
```

---

## 📖 Installation Détaillée

### Étape 1 : Préparation de l'Environnement

#### 1.1 Vérifier la Structure
```bash
# Structure recommandée
/chemin/vers/odoo/
├── addons/                 # Modules officiels Odoo
├── custom-addons/         # 👈 Créer ce dossier si inexistant
├── odoo-bin
├── odoo.conf              # Optionnel
└── requirements.txt
```

#### 1.2 Créer le Dossier custom-addons
```bash
mkdir -p /chemin/vers/odoo/custom-addons
```

### Étape 2 : Installation du Module

#### 2.1 Copier le Module
```bash
# Option A : Copie directe
cp -r theme_blue_custom /chemin/vers/odoo/custom-addons/

# Option B : Clone Git (si versioning)
cd /chemin/vers/odoo/custom-addons/
git clone https://votre-repo/theme_blue_custom.git
```

#### 2.2 Vérifier les Permissions
```bash
# Assurer les bonnes permissions
chmod -R 755 /chemin/vers/odoo/custom-addons/theme_blue_custom
chown -R odoo:odoo /chemin/vers/odoo/custom-addons/theme_blue_custom
```

### Étape 3 : Configuration Odoo

#### 3.1 Option A : Configuration via Fichier
Créer/modifier `odoo.conf` :
```ini
[options]
# Chemins des addons
addons_path = addons,custom-addons

# Base de données
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo

# Interface web
xmlrpc_port = 8069
```

#### 3.2 Option B : Configuration via Ligne de Commande
```bash
python3 odoo-bin \\
  --addons-path=addons,custom-addons \\
  --database=ma_base_de_donnees \\
  --xmlrpc-port=8069
```

### Étape 4 : Démarrage et Installation

#### 4.1 Redémarrer Odoo
```bash
# Arrêter Odoo
sudo systemctl stop odoo
# ou
pkill -f odoo-bin

# Redémarrer avec nouveaux addons
python3 odoo-bin -c odoo.conf
# ou
sudo systemctl start odoo
```

#### 4.2 Installer via Interface Web
1. **Se connecter** à Odoo (http://localhost:8069)
2. **Aller dans Apps**
3. **Supprimer le filtre "Apps"** (important !)
4. **Rechercher "Blue Custom Theme"**
5. **Cliquer sur Installer**
6. **Attendre la fin de l'installation**

---

## ⚙️ Configuration Avancée

### Mode Développement
Pour des modifications fréquentes :
```bash
python3 odoo-bin \\
  --dev=all \\
  --addons-path=addons,custom-addons \\
  --database=ma_base
```

### Installation en Mode Update
Si le module existe déjà :
```bash
python3 odoo-bin \\
  -u theme_blue_custom \\
  --addons-path=addons,custom-addons \\
  --database=ma_base \\
  --stop-after-init
```

### Installation Multi-Database
Pour plusieurs bases :
```bash
# Base 1
python3 odoo-bin -i theme_blue_custom -d base1 --stop-after-init

# Base 2  
python3 odoo-bin -i theme_blue_custom -d base2 --stop-after-init
```

---

## ✅ Vérification

### Checklist Post-Installation

#### Interface Visual
- [ ] Boutons "Créer" sont bleus (`#1667c6`)
- [ ] Boutons "Sauvegarder" sont bleus
- [ ] Focus des champs de formulaire en bleu
- [ ] Liens de navigation en bleu
- [ ] Barres de progression bleues
- [ ] Colonnes Kanban avec hover bleu
- [ ] Aucun élément violet visible

#### Tests Techniques
```bash
# 1. Vérifier que le module est installé
python3 odoo-bin shell -d ma_base
>>> modules = self.env['ir.module.module']
>>> theme_module = modules.search([('name', '=', 'theme_blue_custom')])
>>> print(f"Module installé: {theme_module.state}")

# 2. Vérifier les assets
>>> assets = self.env['ir.ui.view'].search([('name', 'like', 'theme_blue_custom')])
>>> print(f"Assets trouvés: {len(assets)}")
```

#### Debug CSS
1. **F12** → **Elements** → **Computed Styles**
2. Rechercher `--primary` → doit être `#1667c6`
3. Rechercher `.btn-primary` → background doit être bleu

---

## 🎨 Personnalisation

### Changer la Couleur Principale

#### Méthode 1 : Modification des Variables
Éditer `static/src/scss/variables.scss` :
```scss
// Remplacer la couleur principale
$blue-primary: #votre-nouvelle-couleur; // Au lieu de #1667c6

// Exemple : Thème vert
$blue-primary: #27ae60;
```

#### Méthode 2 : Override CSS
Créer un module dérivé :
```scss
// Dans votre nouveau module
$o-brand-primary: #ff6b35; // Orange par exemple
@import 'theme_blue_custom/static/src/scss/theme.scss';
```

### Personnaliser des Composants Spécifiques

#### Boutons Uniquement
```scss
// Modifier seulement les boutons
.btn-primary {
    background-color: #your-color !important;
    border-color: #your-color !important;
}
```

#### Formulaires Uniquement
```scss
// Modifier seulement les focus des formulaires
.form-control:focus {
    border-color: #your-color !important;
    box-shadow: 0 0 0 0.2rem rgba(your-color-rgb, 0.25) !important;
}
```

### Créer des Variantes de Thème

#### Structure pour Multi-Thèmes
```
custom-addons/
├── theme_blue_custom/      # Thème bleu
├── theme_green_custom/     # Thème vert
└── theme_orange_custom/    # Thème orange
```

Chaque thème peut hériter du module de base.

---

## 🔄 Maintenance

### Mise à Jour du Thème
```bash
# 1. Sauvegarder l'ancien
cp -r theme_blue_custom theme_blue_custom_backup

# 2. Copier la nouvelle version
cp -r nouvelle_version/theme_blue_custom /chemin/custom-addons/

# 3. Mettre à jour
python3 odoo-bin -u theme_blue_custom -d ma_base --stop-after-init
```

### Sauvegarde et Restauration
```bash
# Sauvegarde
tar -czf theme_blue_custom_backup.tar.gz theme_blue_custom/

# Restauration
tar -xzf theme_blue_custom_backup.tar.gz -C /chemin/custom-addons/
```

### Surveillance des Performance
```sql
-- Vérifier l'impact sur les assets
SELECT name, arch FROM ir_ui_view 
WHERE name LIKE '%theme_blue_custom%';

-- Temps de chargement des CSS
SELECT key, bundle FROM ir_attachment 
WHERE name LIKE '%.css' AND create_date > NOW() - INTERVAL '1 day';
```

---

## 🛠️ Scripts Utilitaires

### Script d'Installation Automatique
```bash
#!/bin/bash
# install_blue_theme.sh

ODOO_PATH="/opt/odoo"
THEME_PATH="theme_blue_custom"
DATABASE="production"

echo "🚀 Installation du thème bleu..."

# 1. Copier le module
cp -r $THEME_PATH $ODOO_PATH/custom-addons/

# 2. Permissions
chmod -R 755 $ODOO_PATH/custom-addons/$THEME_PATH

# 3. Installation
python3 $ODOO_PATH/odoo-bin \\
  -i theme_blue_custom \\
  -d $DATABASE \\
  --addons-path=$ODOO_PATH/addons,$ODOO_PATH/custom-addons \\
  --stop-after-init

echo "✅ Thème installé ! Redémarrez Odoo."
```

### Script de Vérification
```bash
#!/bin/bash
# check_theme.sh

DATABASE="production"

echo "🔍 Vérification du thème..."

python3 odoo-bin shell -d $DATABASE << EOF
module = self.env['ir.module.module'].search([('name', '=', 'theme_blue_custom')])
if module and module.state == 'installed':
    print("✅ Thème correctement installé")
else:
    print("❌ Thème non installé")
EOF
```

---

## 📞 Support

### En Cas de Problème
1. **Vérifier les logs** : `/var/log/odoo/odoo-server.log`
2. **Mode debug** : `--log-level=debug`
3. **Tester en mode développement** : `--dev=all`

### Contacts
- **Documentation** : Ce guide
- **Support technique** : support@votre-entreprise.com
- **Issues** : GitHub/GitLab Issues

---

**Guide créé avec ❤️ pour faciliter votre expérience Odoo !**