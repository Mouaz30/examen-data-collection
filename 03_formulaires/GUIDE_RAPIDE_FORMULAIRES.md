# Guide rapide — Google Forms et KoboToolbox

## 1. Créer le Google Form automatiquement

1. Ouvrir <https://script.google.com> avec votre compte Google.
2. Cliquer sur **Nouveau projet**.
3. Ouvrir `creer_google_form.gs`, copier tout son contenu et remplacer le contenu de `Code.gs`.
4. Dans la liste des fonctions, choisir `creerFormulaireEvaluation`, puis cliquer sur **Exécuter**.
5. Autoriser le script. Si Google affiche « application non validée », cliquer sur **Paramètres avancés**, puis continuer vers le projet.
6. Ouvrir le **Journal d’exécution** et copier :
   - `LIEN À PARTAGER` ;
   - `LIEN DE MODIFICATION` ;
   - `RÉPONSES GOOGLE SHEETS`.

Le script crée les 6 sections, les branchements conditionnels et la feuille des réponses. Le niveau de satisfaction est calculé automatiquement dans l’onglet **Niveaux de satisfaction** après chaque réponse.

## 2. Créer le formulaire KoboToolbox

1. Se connecter à <https://kf.kobotoolbox.org>.
2. Cliquer sur **NOUVEAU**.
3. Choisir **Importer un XLSForm**.
4. Importer `evaluation_application_kobo.xlsx`.
5. Cliquer sur **Créer le projet**, puis **Aperçu** pour vérifier.
6. Cliquer sur **Déployer**, ouvrir le formulaire et copier son lien public.

Le XLSForm contient les champs obligatoires, les conditions d’affichage et le calcul automatique du niveau de satisfaction.

## 3. À conserver dans le projet

Coller les deux liens publics dans `liens_formulaires.txt` :

```text
Google Forms : COLLER_ICI_LE_LIEN_PUBLIC
KoboToolbox : COLLER_ICI_LE_LIEN_PUBLIC
```
