# Dati del menu aggiornati sul menu A4 di dicembre 2026 (menu-a4-ristorante-degli-orti.pdf).
# NESSUN PREZZO, per scelta del cliente.
# Campi: (nome_it, nome_en, desc_it, desc_en, allergeni, vegetariano, nota)
# nota: "*" = prodotto congelato all'origine, "**" = fresco abbattuto e congelato in loco

ANTIPASTI = [
    ("Tagliere degli Orti", "Degli Orti sharing board", "Salumi e formaggi umbri, bruschette, torta al testo", "Umbrian cured meats and cheeses, bruschetta, torta al testo flatbread", "1-3-7", False, ""),
    ("Tagliere vegetariano", "Vegetarian sharing board", "Formaggi umbri, bruschette, verdure, torta al testo", "Umbrian cheeses, bruschetta, vegetables, torta al testo flatbread", "1-3-7", True, ""),
    ("Crostini al paté", "Crostini with chicken liver pâté", "", "", "1-7", False, ""),
    ("Fantasia di bruschette", "Bruschetta selection", "", "", "1", True, ""),
    ("Pappa al pomodoro con stracciatella di burrata", "Tomato and bread soup with burrata stracciatella", "", "", "1-7", True, ""),
    ("Scamorza al coccio con guanciale, noci e miele", "Baked scamorza cheese with guanciale (cured pork cheek), walnuts and honey", "", "", "7-8", False, ""),
    ("Scamorza al coccio, noci e miele", "Baked scamorza cheese with walnuts and honey", "", "", "7-8", True, ""),
    ("Panzanella", "Panzanella", "Insalata, pomodori, cipolla, pane", "Lettuce, tomatoes, onion, bread", "1", True, ""),
]

PRIMI = [
    ("Strangozzi alla norcina", "Strangozzi Norcia-style", "Salsa di funghi e olive, salsiccia umbra, panna", "Mushroom and olive sauce, Umbrian sausage, cream", "1-3-7", False, ""),
    ("Strangozzi della casa", "House strangozzi", "Salsa umbra di funghi e olive, panna", "Umbrian mushroom and olive sauce, cream", "1-3-7", True, ""),
    ("Strangozzi al tartufo", "Strangozzi with truffle", "Con tartufo scorzone di Assisi", "With Assisi scorzone truffle", "1-3-7", True, "*"),
    ("Strangozzi al ragù di cinghiale", "Strangozzi with wild boar ragù", "", "", "1-3-9-12", False, "*"),
    ("Strangozzi Brancaleone", "Strangozzi Brancaleone", "Pomodorini, fave, ricotta salata", "Cherry tomatoes, broad beans, ricotta salata", "1-3-7", True, ""),
    ("Foglie d’ulivo al pesto umbro d’erbette", "Olive-leaf-shaped pasta with Umbrian herb pesto", "", "", "1-8", True, ""),
    ("Tortelli ripieni", "Filled tortelli", "", "", "1-3-7", True, "**"),
    ("Cappelletti in brodo", "Cappelletti in broth", "Pasta ripiena in brodo", "Small filled pasta in broth", "1-3-9", False, ""),
    ("Zuppa rustica di legumi e cereali", "Rustic pulse and grain soup", "La zuppa contiene fave", "The soup contains broad beans (fava)", "1-9", True, ""),
]

SECONDI = [
    ("Salsicce umbre alla griglia", "Grilled Umbrian sausages", "", "", "", False, ""),
    ("Tagliata all’olio bio di Assisi", "Sliced steak (tagliata) with organic Assisi olive oil", "Rucola e pomodorini", "Rocket and cherry tomatoes", "", False, ""),
    ("Maialino al forno", "Roast suckling pig", "", "", "", False, ""),
    ("Faraona al coccio", "Guinea fowl cooked in a clay pot", "", "", "7-12", False, ""),
    ("Pollo alla cacciatora", "Hunter’s-style chicken (cacciatora)", "", "", "12", False, ""),
    ("Strapazzata di uova al tartufo", "Scrambled eggs with truffle", "Con tartufo scorzone di Assisi", "With Assisi scorzone truffle", "3", True, ""),
    ("Lasagnetta di verdure", "Vegetable lasagne", "", "", "7-9", True, ""),
]

CONTORNI = [
    ("Patate arrosto", "Roast potatoes", "", "", "", True, ""),
    ("Erba campagnola", "Country greens", "", "", "", True, ""),
    ("Polpettine vegetariane", "Vegetarian meatballs", "", "", "1-7", True, ""),
    ("Misto di verdure al forno", "Oven-roasted mixed vegetables", "", "", "", True, ""),
    ("Insalata mista o verde", "Mixed or green salad", "", "", "", True, ""),
    ("Insalata di pomodori", "Tomato salad", "", "", "", True, ""),
]

INSALATE = [
    ("Insalata degli Orti", "Degli Orti salad", "Valeriana, caciotta, noci", "Lamb’s lettuce, caciotta cheese, walnuts", "7-8", True, ""),
    ("Insalata di ceci", "Chickpea salad", "Pomodorini, rucola, grana", "Cherry tomatoes, rocket, grana (hard cheese)", "7", True, ""),
    ("Insalata caprese", "Caprese salad", "Pomodoro, mozzarella, basilico", "Tomato, mozzarella, basil", "7", True, ""),
]

DOLCI = [
    ("Dolce alle mele con gelato", "Apple cake with ice cream", "", "", "1-3-7", False, ""),
    ("Tortino al cioccolato con gelato", "Chocolate cake with ice cream", "", "", "1-3-7", False, ""),
    ("Cheesecake ai frutti di bosco", "Wild berry cheesecake", "", "", "1-3-7", False, ""),
    ("Panna cotta", "Panna cotta", "", "", "1-3-7", False, ""),
    ("Tozzetti e vin dolce", "Tozzetti and vin dolce", "Biscotti alle mandorle con vino bianco dolce", "Almond biscuits with a sweet white wine", "1-3-7", False, ""),
    ("Tozzetti e passito", "Tozzetti and passito", "Biscotti alle mandorle con passito", "Almond biscuits with passito, a sweet red wine", "1-3-7", False, ""),
    ("Sorbetto al limone", "Lemon sorbet", "", "", "1-3-7", False, ""),
]

# (nome, cantina, uvaggio_it, uvaggio_en, al_bicchiere)
BIANCHI = [
    ("Assisi Bianco DOP", "Cantina Sportoletti", "100% Grechetto", "100% Grechetto", True),
    ("Villa Conversino IGT Bio", "Cantina di Filippo", "Trebbiano, Grechetto", "Trebbiano, Grechetto", True),
    ("Chardonnay", "Tenuta Col Falco", "100% Chardonnay", "100% Chardonnay", False),
    ("Villa Fidelia IGT", "Cantina Sportoletti", "50% Grechetto, 50% Chardonnay", "50% Grechetto, 50% Chardonnay", False),
    ("Farandola IGT Bio", "Cantina di Filippo", "100% Trebbiano Spoletino", "100% Trebbiano Spoletino", False),
    ("Bianco frizzante", "Cantine di Bettona", "", "", False),
]
ROSSI = [
    ("Assisi Rosso DOP", "Cantina Sportoletti", "50% Sangiovese, 30% Merlot, 20% Cabernet Sauvignon", "50% Sangiovese, 30% Merlot, 20% Cabernet Sauvignon", True),
    ("Villa Conversino IGT Bio", "Cantina di Filippo", "85% Sangiovese, 15% uva autoctona e bacche rosse", "85% Sangiovese, 15% native grapes and red berries", True),
    ("Villa Fidelia IGT", "Cantina Sportoletti", "70% Merlot, 20% Cabernet Sauvignon, 10% Cabernet Franc", "70% Merlot, 20% Cabernet Sauvignon, 10% Cabernet Franc", False),
    ("Rosso di Montefalco", "Tenuta Col Falco", "60% Sangiovese, 25% Merlot, 15% uva autoctona", "60% Sangiovese, 25% Merlot, 15% native grapes", False),
    ("Sagrantino di Montefalco DOCG", "Tenuta Col Falco", "100% Sagrantino", "100% Sagrantino", False),
    ("Merlot IGT", "Tenuta Col Falco", "100% Merlot", "100% Merlot", False),
]

BEVANDE = [
    ("Acqua alla spina microfiltrata", "Filtered water", "Naturale o frizzante", "Still or sparkling", "", False, ""),
    ("Birra italiana in bottiglia", "Italian bottled beer", "330 ml · 660 ml", "330 ml · 660 ml", "", False, ""),
    ("Birra artigianale “Flea”", "“Flea” craft beer", "300 ml · 750 ml", "300 ml · 750 ml", "", False, ""),
    ("Birra artigianale “Flea” senza glutine", "“Flea” gluten-free craft beer", "750 ml", "750 ml", "", False, ""),
    ("Bibite in lattina", "Canned soft drinks", "", "", "", False, ""),
    ("Succhi di frutta", "Fruit juices", "", "", "", False, ""),
    ("Cesto di torta al testo", "Basket of torta al testo flatbread", "Il pane tipico umbro", "Traditional Umbrian flatbread", "1-7", False, ""),
]

CAFFE = [
    ("Espresso", "Espresso", "", ""), ("Espresso decaffeinato", "Decaf espresso", "", ""),
    ("Americano", "Americano", "", ""), ("Cappuccino", "Cappuccino", "", ""),
    ("Tè, tisana", "Tea, herbal infusion", "", ""), ("Amari", "Amaro (Italian herbal liqueurs)", "", ""),
    ("Grappa", "Grappa", "", ""), ("Vin dolce", "Vin dolce", "Vino bianco umbro da dessert", "Umbrian white dessert wine"),
    ("Passito di Montefalco", "Passito di Montefalco", "Vino rosso umbro da dessert", "Umbrian red dessert wine"),
]

ALLERGENI = [
    ("Cereali contenenti glutine", "Cereals containing gluten"), ("Crostacei", "Crustaceans"), ("Uova", "Eggs"),
    ("Pesce", "Fish"), ("Arachidi", "Peanuts"), ("Soia", "Soya"), ("Latte e derivati", "Milk"),
    ("Frutta a guscio", "Nuts"), ("Sedano", "Celery"), ("Senape", "Mustard"), ("Sesamo", "Sesame seeds"),
    ("Anidride solforosa e solfiti", "Sulphur dioxide and sulphites"), ("Lupini", "Lupin"), ("Molluschi", "Molluscs"),
]

# Nomi brevi degli allergeni, come nel menu cartaceo (numerazione Reg. UE 1169/2011)
ALLERGENI_BREVI = {
    1: ("glutine", "gluten"), 2: ("crostacei", "crustaceans"), 3: ("uova", "eggs"), 4: ("pesce", "fish"),
    5: ("arachidi", "peanuts"), 6: ("soia", "soya"), 7: ("latte", "milk"), 8: ("frutta a guscio", "nuts"),
    9: ("sedano", "celery"), 10: ("senape", "mustard"), 11: ("sesamo", "sesame"),
    12: ("anidride solforosa e solfiti", "sulphur dioxide and sulphites"), 13: ("lupini", "lupin"), 14: ("molluschi", "molluscs"),
}
