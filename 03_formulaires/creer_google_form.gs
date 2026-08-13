/**
 * Crée automatiquement le Google Form « Évaluation de l’application web »
 * ainsi qu'un Google Sheet destiné aux réponses.
 *
 * Utilisation :
 * 1. Ouvrir https://script.google.com et créer un nouveau projet.
 * 2. Remplacer le contenu de Code.gs par ce fichier.
 * 3. Exécuter creerFormulaireEvaluation et accepter les autorisations.
 * 4. Copier les trois liens affichés dans le journal d’exécution.
 */
function creerFormulaireEvaluation() {
  const form = FormApp.create("Évaluation de l’application web", true);
  form
    .setDescription(
      "Ce questionnaire permet d’évaluer l’interface, les fonctionnalités et la performance de l’application web."
    )
    .setConfirmationMessage(
      "Merci pour votre précieux retour ! Vos commentaires nous aideront à améliorer l’application."
    )
    .setProgressBar(true)
    .setShuffleQuestions(false)
    .setAcceptingResponses(true);

  // Section 1 — Informations
  form.addSectionHeaderItem().setTitle("Section 1 — Informations");
  form.addDateItem().setTitle("1. Date de l’évaluation").setRequired(true);
  form.addTextItem().setTitle("2. Votre nom (facultatif)").setRequired(false);

  const role = form
    .addMultipleChoiceItem()
    .setTitle("3. Votre rôle / profession")
    .setRequired(true);

  const pageAutreProfession = form
    .addPageBreakItem()
    .setTitle("Précision de la profession");
  form.addTextItem().setTitle("Autre profession").setRequired(true);

  const pageAcces = form.addPageBreakItem().setTitle("Accès à l’application");
  form
    .addMultipleChoiceItem()
    .setTitle("4. Comment avez-vous accédé à l’application ?")
    .setChoiceValues(["Ordinateur", "Tablette", "Smartphone"])
    .setRequired(true);

  const premiereUtilisation = form
    .addMultipleChoiceItem()
    .setTitle("5. Est-ce votre première utilisation de l’application ?")
    .setRequired(true);

  const pageFrequence = form
    .addPageBreakItem()
    .setTitle("Fréquence d’utilisation");
  form
    .addMultipleChoiceItem()
    .setTitle("Combien de fois l’avez-vous utilisée auparavant ?")
    .setChoiceValues(["2 à 3 fois", "4 à 5 fois", "Plus de 5 fois"])
    .setRequired(true);

  // Section 2 — Première impression et interface
  const pageInterface = form
    .addPageBreakItem()
    .setTitle("Section 2 — Première impression et interface")
    .setHelpText("Indiquez votre niveau d’accord pour chaque affirmation.");
  form
    .addGridItem()
    .setTitle("Interface et utilisation")
    .setRows([
      "6. L’interface est attrayante et bien conçue",
      "7. L’application est facile à naviguer",
      "8. Les menus et les boutons sont clairement libellés",
      "9. L’application se charge rapidement",
      "10. L’application fonctionne bien sur mon appareil",
    ])
    .setColumns([
      "Tout à fait en désaccord",
      "En désaccord",
      "Neutre",
      "D’accord",
      "Tout à fait d’accord",
    ])
    .setRequired(true);

  // Section 3 — Fonctionnalités et performance
  form
    .addPageBreakItem()
    .setTitle("Section 3 — Fonctionnalités et performance");
  form
    .addCheckboxItem()
    .setTitle("11. Quelles fonctionnalités avez-vous testées ?")
    .setChoiceValues([
      "Collecte (scraping) de données",
      "Téléchargement",
      "Remplissage du formulaire",
      "Tableau de bord des données",
    ])
    .setRequired(true);
  form
    .addGridItem()
    .setTitle("Fonctionnalités et performance")
    .setRows([
      "12. Les fonctionnalités répondent à mes besoins",
      "13. Les fonctionnalités sont faciles à utiliser",
      "14. Les résultats fournis sont précis",
      "15. L’application m’aide à accomplir mes tâches efficacement",
      "16. Les instructions et l’aide sont claires et utiles",
    ])
    .setColumns([
      "Tout à fait en désaccord",
      "En désaccord",
      "Neutre",
      "D’accord",
      "Tout à fait d’accord",
    ])
    .setRequired(true);

  // Section 4 — Problèmes rencontrés
  form.addPageBreakItem().setTitle("Section 4 — Problèmes rencontrés");
  const problemes = form
    .addMultipleChoiceItem()
    .setTitle("17. Avez-vous rencontré des problèmes ou des erreurs ?")
    .setRequired(true);

  const pageDetailsProblemes = form
    .addPageBreakItem()
    .setTitle("Détails des problèmes");
  form
    .addCheckboxItem()
    .setTitle("18. Quel(s) type(s) de problème(s) ?")
    .setChoiceValues([
      "Erreur de chargement",
      "Problème d’affichage",
      "Fonctionnalité non fonctionnelle",
      "Perte de données",
      "Performance lente",
      "Interface confuse",
      "Autre",
    ])
    .setRequired(true);
  form
    .addParagraphTextItem()
    .setTitle("19. Veuillez décrire le(s) problème(s) en détail")
    .setRequired(true);

  // Section 5 — Satisfaction générale
  const pageSatisfaction = form
    .addPageBreakItem()
    .setTitle("Section 5 — Satisfaction générale");
  form
    .addScaleItem()
    .setTitle("20. Note globale de l’application")
    .setHelpText(
      "Le niveau sera calculé dans le fichier de réponses : 9–10 Excellent, 7–8 Très bon, 5–6 Bon, 3–4 Passable, 0–2 Médiocre."
    )
    .setBounds(0, 10)
    .setLabels("0 — Très insatisfait", "10 — Excellent")
    .setRequired(true);
  form
    .addMultipleChoiceItem()
    .setTitle("22. Recommanderiez-vous cette application ?")
    .setChoiceValues([
      "Oui, sans hésiter",
      "Oui, probablement",
      "Peut-être",
      "Probablement pas",
      "Non",
    ])
    .setRequired(true);
  form
    .addMultipleChoiceItem()
    .setTitle("23. Utiliseriez-vous cette application à nouveau ?")
    .setChoiceValues([
      "Oui, régulièrement",
      "Oui, occasionnellement",
      "Peut-être",
      "Probablement pas",
      "Non",
    ])
    .setRequired(true);

  // Section 6 — Commentaires et suggestions
  form
    .addPageBreakItem()
    .setTitle("Section 6 — Commentaires et suggestions");
  form
    .addParagraphTextItem()
    .setTitle("24. Quels sont les principaux points forts de cette application ?")
    .setRequired(true);
  form
    .addParagraphTextItem()
    .setTitle("25. Qu’est-ce qui pourrait être amélioré ?")
    .setRequired(true);
  form
    .addParagraphTextItem()
    .setTitle("26. Quelles fonctionnalités manquantes aimeriez-vous voir ajoutées ?")
    .setRequired(false);
  form
    .addParagraphTextItem()
    .setTitle("27. Commentaires ou suggestions supplémentaires")
    .setRequired(false);

  // Branchements conditionnels
  role.setChoices([
    role.createChoice("Étudiant", pageAcces),
    role.createChoice("Enseignant", pageAcces),
    role.createChoice("Chercheur", pageAcces),
    role.createChoice("Analyste de données", pageAcces),
    role.createChoice("Développeur", pageAcces),
    role.createChoice("Chef de projet", pageAcces),
    role.createChoice("Autre", pageAutreProfession),
  ]);
  premiereUtilisation.setChoices([
    premiereUtilisation.createChoice("Oui", pageInterface),
    premiereUtilisation.createChoice("Non", pageFrequence),
  ]);
  problemes.setChoices([
    problemes.createChoice("Oui", pageDetailsProblemes),
    problemes.createChoice("Non", pageSatisfaction),
  ]);

  // Feuille Google Sheets pour les réponses et le niveau calculé.
  const spreadsheet = SpreadsheetApp.create(
    "Réponses — Évaluation de l’application web"
  );
  form.setDestination(FormApp.DestinationType.SPREADSHEET, spreadsheet.getId());
  const resume = spreadsheet.insertSheet("Niveaux de satisfaction");
  resume.appendRow([
    "Horodatage",
    "Identifiant de réponse",
    "Note globale",
    "Niveau de satisfaction",
  ]);

  PropertiesService.getScriptProperties().setProperty(
    "EVALUATION_SPREADSHEET_ID",
    spreadsheet.getId()
  );
  ScriptApp.newTrigger("enregistrerNiveauSatisfaction")
    .forForm(form)
    .onFormSubmit()
    .create();

  Logger.log("LIEN À PARTAGER : " + form.getPublishedUrl());
  Logger.log("LIEN DE MODIFICATION : " + form.getEditUrl());
  Logger.log("RÉPONSES GOOGLE SHEETS : " + spreadsheet.getUrl());
}

/** Calcule la question 21 après chaque envoi et l’enregistre dans Sheets. */
function enregistrerNiveauSatisfaction(e) {
  const reponses = e.response.getItemResponses();
  let note = null;

  for (let i = 0; i < reponses.length; i++) {
    if (reponses[i].getItem().getTitle() === "20. Note globale de l’application") {
      note = Number(reponses[i].getResponse());
      break;
    }
  }

  if (note === null || Number.isNaN(note)) return;

  const niveau =
    note >= 9 ? "Excellent" :
    note >= 7 ? "Très bon" :
    note >= 5 ? "Bon" :
    note >= 3 ? "Passable" : "Médiocre";

  const spreadsheetId = PropertiesService.getScriptProperties().getProperty(
    "EVALUATION_SPREADSHEET_ID"
  );
  const sheet = SpreadsheetApp.openById(spreadsheetId).getSheetByName(
    "Niveaux de satisfaction"
  );
  sheet.appendRow([
    new Date(),
    e.response.getId(),
    note,
    niveau,
  ]);
}

