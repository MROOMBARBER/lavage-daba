"""Published services, local guidance and booking options for lavagedaba.com."""

SITE = "https://lavagedaba.com"
PHONE = "212661389143"
CITY = "/lavage-auto-domicile-casablanca/"
AREA = "/zones-desservies/"
INTERIOR = "/nettoyage-interieur-voiture-casablanca/"
VIP = "/lavage-complet-voiture-casablanca/"

PACKS = [
    dict(name="Éclat", slug="pack-eclat", price=100, time="45 min",
         image="mousse", subtitle="Pour l’entretien régulier",
         features=["Aspiration et dépoussiérage", "Lavage moussant de la carrosserie",
                   "Vitres et encadrements", "2 produits de nettoyage"]),
    dict(name="Pro Gold", slug="pro-gold", price=150, time="1 h 15",
         image="jantes", subtitle="Pour une finition brillante",
         features=["Aspiration minutieuse et soin des plastiques", "Shampoing lustrant anti-traces",
                   "6 produits spécialisés", "Parfum d’habitacle offert"]),
    dict(name="VIP Complet", slug="vip-complet", price=800, time="2 h 30 et +",
         image="cuir", subtitle="Pour un nettoyage en profondeur",
         features=["Shampouinage des sièges et moquettes", "Soin du cuir et traitement antibactérien",
                   "Lavage et décontamination extérieure", "Cire de protection"]),
]

ZONES = {
    "maarif": ("Maârif", "Dans un parking souterrain, vérifiez le règlement de la copropriété et l’aération. Indiquez la rue, le niveau du parking et, si nécessaire, la présence d’un gardien à l’entrée."),
    "ain-diab": ("Aïn Diab", "Sur la Corniche, le point d’accès à une résidence peut se trouver dans une rue parallèle. Partagez l’entrée du parking et vérifiez que le lavage y est autorisé."),
    "anfa": ("Anfa", "Pour une villa ou une résidence à Anfa, indiquez le portail à utiliser et l’espace autour du véhicule. Pour un grand SUV, prévoyez assez de place pour ouvrir le coffre et les portières."),
    "oasis": ("Oasis", "Près de la gare de l’Oasis, envoyez la rue et l’entrée exacte de votre cour ou de votre garage. Signalez une rampe étroite ou un accès en sous-sol dès la prise de rendez-vous."),
    "californie": ("Californie", "Si votre voiture est garée dans une allée privée, précisez comment accéder à la cour. Pour le pack VIP, laissez les sièges et les tapis dégagés et prévoyez un temps de séchage."),
    "sidi-maarouf": ("Sidi Maârouf", "Près de Casanearshore, précisez le bâtiment et l’entrée du parking. Pour un lavage au bureau, vérifiez avec le gestionnaire que l’équipe peut accéder à la voiture et travailler sur place."),
    "ain-chock": ("Aïn Chock", "Le secteur d’Aïn Chock est étendu. Une rue et un point de repère nous aident à organiser le trajet. Précisez si le véhicule se trouve dans une cour, un garage ou un parking partagé."),
    "bouskoura": ("Bouskoura", "Indiquez si vous êtes à Bouskoura-centre, à Ville Verte ou dans un autre secteur. Nous vérifions l’adresse, le déplacement, le créneau et le montant total avant de confirmer votre rendez-vous."),
}
OTHERS = ["Bourgogne", "CIL", "Gauthier", "Polo", "Racine", "Val Fleuri"]

QUESTIONS = [
    ("Où peut-on laver ma voiture ?", "Chez vous, au bureau, dans une cour ou un parking autorisé. Vérifiez que l’équipe peut entrer et ouvrir les portières. Pour un parking collectif, demandez l’accord du gestionnaire."),
    ("Dois-je prévoir de l’eau ou de l’électricité ?", "Nous venons avec notre matériel autonome. Selon la formule et les conditions sur place, un accès à l’eau ou à une prise peut être utile. Nous le vérifions avec vous sur WhatsApp."),
    ("Combien de temps dure un lavage ?", "Comptez environ 45 minutes pour Éclat, 1 h 15 pour Pro Gold et au moins 2 h 30 pour VIP Complet. La durée varie selon la voiture et son état. Les tissus shampouinés peuvent demander un temps de séchage supplémentaire."),
    ("Le déplacement est-il inclus ?", "Oui, à Casablanca. Pour Bouskoura et les adresses en périphérie, envoyez votre localisation sur WhatsApp afin de confirmer le déplacement et le tarif total."),
    ("Quand mon rendez-vous est-il confirmé ?", "Envoyez le message préparé dans WhatsApp. Votre rendez-vous est fixé lorsque notre équipe vous confirme le lieu, le tarif et l’heure. Aucun paiement en ligne n’est demandé."),
    ("Comment régler le lavage ?", "Vous pouvez régler en espèces sur place. Pour modifier votre rendez-vous, répondez directement à notre équipe dans la même conversation WhatsApp."),
]

PAGES = {
    "/": ("Lavage auto à domicile Casablanca dès 100 DH | Lavage Daba",
          "Lavage intérieur et extérieur chez vous ou au bureau à Casablanca, dès 100 DH. Déplacement inclus à Casablanca. Réservez sur WhatsApp 7j/7, de 8 h à 20 h."),
    CITY: ("Prix du lavage auto à domicile à Casablanca | Lavage Daba",
           "Comparez les tarifs du lavage voiture à domicile à Casablanca. Éclat à 100 DH, Pro Gold à 150 DH et VIP Complet à 800 DH. Prix, durée et réservation."),
    INTERIOR: ("Nettoyage intérieur de voiture à Casablanca | Lavage Daba",
               "Aspiration, nettoyage des plastiques, soin du cuir et shampouinage selon le pack. Comparez les formules à domicile à Casablanca et réservez sur WhatsApp."),
    VIP: ("Lavage complet de voiture à Casablanca | VIP à 800 DH",
          "Lavage VIP Complet à domicile à Casablanca. Shampouinage des sièges et moquettes, soin du cuir, décontamination extérieure et cire protectrice à 800 DH."),
    AREA: ("Zones de lavage auto à domicile à Casablanca | Lavage Daba",
           "Trouvez votre quartier à Casablanca, vérifiez l’accès à votre parking et réservez un lavage de voiture à domicile. Déplacement à Bouskoura sur confirmation."),
}

def zone_url(slug):
    return f"/lavage-auto-domicile-{slug}/"


for slug, (name, detail) in ZONES.items():
    PAGES[zone_url(slug)] = (
        f"Lavage auto à domicile à {name} | Lavage Daba",
        f"Lavage intérieur et extérieur à {name}. {detail.split('.')[0]}. Vérifiez les disponibilités sur WhatsApp."
    )

VEHICLES = [
    "Dacia Sandero",
    "Dacia Logan",
    "Dacia Duster",
    "Renault Clio",
    "Peugeot 208",
    "Peugeot 3008",
    "Hyundai Tucson",
    "Volkswagen Golf",
    "Volkswagen Tiguan",
    "Mercedes-Benz Classe C",
    "Audi A3",
    "Fiat 500",
    "Toyota Yaris",
    "Porsche 911",
    "Porsche Cayenne",
    "Porsche Cayenne Coupé",
    "Porsche Macan",
    "Porsche Panamera",
    "Porsche Taycan",
    "Ferrari 296 GTB",
    "Ferrari 488",
    "Ferrari F8 Tributo",
    "Ferrari Roma",
    "Ferrari SF90",
    "Ferrari Purosangue",
    "Lamborghini Urus",
    "Lamborghini Huracán",
    "Lamborghini Revuelto",
    "Lamborghini Aventador",
    "Mercedes-Benz Classe S",
    "Mercedes-Benz Classe G",
    "Mercedes-Benz G63 AMG",
    "Mercedes-Benz GLE Coupé",
    "Mercedes-Benz AMG GT",
    "Mercedes-Benz Maybach",
    "BMW M3",
    "BMW M4",
    "BMW M5",
    "BMW M8",
    "BMW X5 M",
    "BMW X6 M",
    "BMW XM",
    "BMW Série 7",
    "Audi RS3",
    "Audi RS5",
    "Audi RS6",
    "Audi RS7",
    "Audi RS Q8",
    "Audi R8",
    "Audi e-tron GT",
    "Range Rover Sport",
    "Range Rover Vogue",
    "Range Rover Autobiography",
    "Range Rover Defender",
    "Bentley Bentayga",
    "Bentley Continental GT",
    "Bentley Flying Spur",
    "Rolls-Royce Cullinan",
    "Rolls-Royce Ghost",
    "Rolls-Royce Phantom",
    "Rolls-Royce Spectre",
    "Aston Martin DB11",
    "Aston Martin DB12",
    "Aston Martin Vantage",
    "Aston Martin DBX",
    "Maserati Ghibli",
    "Maserati Levante",
    "Maserati Grecale",
    "Maserati MC20",
    "McLaren 570S",
    "McLaren 720S",
    "McLaren 750S",
    "McLaren Artura",
    "Jaguar F-Type",
    "Jaguar F-Pace",
    "Jaguar XJ",
]
