"""Algemene categoriecontent; productspecifieke aanbevelingen staan in de productdata."""

CONTENT = {
    "hero": {
        "h1": (
            "De {product_count} beste PFAS-vrije keramische hapjespannen van {selected_size} cm "
            "(2026)"
        ),
        "paragraphs": [
            (
                "Op deze pagina vergelijken we {product_count} keramische hapjespannen van "
                "{selected_size} cm waarvan voor het exacte model voldoende is bevestigd dat de "
                "keramische antiaanbaklaag zonder PFAS wordt geproduceerd. We vergelijken onder "
                "meer constructie, inhoud, bakoppervlak, handgrepen, deksel, oven- en "
                "inductiegeschiktheid, onderhoud en prijs."
            ),
            (
                "De beoordelingen zijn redactioneel en gebaseerd op productspecificaties, "
                "fabrikantdocumentatie, beschikbare onafhankelijke tests en relevante "
                "gebruikerservaringen. Winkelbeoordelingen worden niet rechtstreeks overgenomen "
                "als onze score. De nadruk ligt op veelzijdige hapjespannen voor bakken, "
                "sudderen, sauzen en complete éénpansgerechten."
            ),
        ],
    },

    "products_section": {
        "h2": (
            "De {product_count} geselecteerde PFAS-vrije keramische hapjespannen van "
            "{selected_size} cm"
        ),
        "intro": (
            "In de productkaarten zie je per hapjespan de belangrijkste eigenschappen, onze "
            "beoordeling, voor- en nadelen en eventuele Beste keuze-, Budget keuze- of Premium "
            "keuze-badge."
        ),
        "comparison_title": (
            "Vergelijking: {product_count} PFAS-vrije keramische hapjespannen van {selected_size} "
            "cm"
        ),
        "comparison_intro": (
            "Gebruik de vergelijkingstabel om de belangrijkste verschillen in constructie, "
            "inhoud, bodemdiameter, ovenbestendigheid, handgrepen, deksel en andere relevante "
            "eigenschappen naast elkaar te bekijken."
        ),
    },

    "price_guide": {
        "title": "Prijsniveaus binnen deze vergelijking",
        "intro": (
            "De prijsniveaus geven aan waar een hapjespan qua reguliere verkoopprijs binnen het "
            "betreffende formaat valt. Tijdelijke aanbiedingen bepalen het prijsniveau niet."
        ),
        "outro": (
            "Een hoger prijsniveau betekent niet automatisch een hogere beoordeling. Een duurdere "
            "hapjespan moet de meerprijs onderbouwen met bijvoorbeeld een betere constructie, "
            "meer gebruiksmogelijkheden of andere relevante voordelen."
        ),
        # De juiste prijstabel wordt gekozen op basis van het geselecteerde formaat.
        "ranges_by_size": {
            "24": [
                {"label": "€", "description": "Tot en met €40"},
                {"label": "€€", "description": "Tussen €40 en €70"},
                {"label": "€€€", "description": "Tussen €70 en €100"},
                {"label": "€€€€", "description": "Boven €100"},
            ],
            "28": [
                {"label": "€", "description": "Tot en met €40"},
                {"label": "€€", "description": "Tussen €40 en €80"},
                {"label": "€€€", "description": "Tussen €80 en €140"},
                {"label": "€€€€", "description": "Boven €140"},
            ],
        },
    },

    "how_we_assess": {
        "title": "Zo beoordelen we keramische hapjespannen",
        "intro": (
            "We nemen alleen modellen op die verkrijgbaar zijn voor Nederlandse consumenten en "
            "waarvan voor het exacte model voldoende is bevestigd dat de antiaanbaklaag keramisch "
            "is en zonder PFAS wordt geproduceerd. De PFAS-status is een toelatingsvoorwaarde en "
            "levert op zichzelf geen hogere score op."
        ),
        "criteria_intro": (
            "De sterrenbeoordeling is opgebouwd uit vijf onderdelen. Elk onderdeel telt voor het "
            "aangegeven deel mee in de eindscore:"
        ),
        "score_weights": [
            {"criterion": "Bakresultaat en temperatuurregeling", "weight": "25%"},
            {"criterion": "Constructie en verwachte duurzaamheid", "weight": "25%"},
            {"criterion": "Capaciteit, ontwerp en gebruiksgemak", "weight": "20%"},
            {"criterion": "Reiniging en onderhoud", "weight": "15%"},
            {"criterion": "Prijs-kwaliteitverhouding", "weight": "15%"},
        ],
        "evidence": (
            "Voor de beoordeling gebruiken we controleerbare productspecificaties, "
            "fabrikantdocumentatie, beschikbare onafhankelijke tests en relevante "
            "gebruikerservaringen. Een individuele gebruikersreview bepaalt de score niet. "
            "Terugkerende en productspecifieke ervaringen kunnen wel meewegen wanneer ze "
            "voldoende zijn onderbouwd. Winkelgemiddelden vormen niet onze sterrenbeoordeling."
        ),
        "score_explanation": (
            "We beoordelen ieder onderdeel op een schaal van 1 tot 5 en berekenen daarvan een "
            "gewogen gemiddelde. De uiteindelijke beoordeling wordt weergegeven in stappen van "
            "een halve ster. Alleen producten met minimaal 3,5 sterren worden opgenomen."
        ),
        "review_note": (
            "Een terugkerend reviewsignaal over bijvoorbeeld afnemende antiaanbakwerking, "
            "slijtage van de coating, vervorming van de bodem of losrakende handgrepen kan "
            "meewegen in de score zonder dat dit automatisch als zichtbaar nadeel bij het product "
            "wordt vermeld. Is een kwaliteitsprobleem voldoende sterk en structureel, dan "
            "beoordelen we eerst opnieuw of het product nog in de selectie thuishoort."
        ),
        "testing_note": (
            "De beoordeling is gebaseerd op de beschikbare informatie. We vermelden het wanneer "
            "we een product zelf hebben getest; zonder die vermelding is geen eigen praktijktest "
            "uitgevoerd."
        ),
        "outro": (
            "Ontbreekt essentiële informatie om een product betrouwbaar te beoordelen, dan nemen "
            "we het niet op. Prijzen, voorraad en productspecificaties kunnen veranderen."
        ),
    },

    "awards": {
        "title": "Wat betekenen onze badges?",
        "intro": (
            "Badges worden alleen toegekend wanneer binnen de actuele selectie een duidelijke "
            "kandidaat aanwezig is. Een categorie hoeft daarom niet altijd alle drie de badges te "
            "bevatten."
        ),
        "items": [
            (
                "<strong>🏆 Beste keuze:</strong> de sterkste totale combinatie van kwaliteit, "
                "constructie, gebruiksgemak, onderbouwing en prijs-kwaliteit binnen de selectie."
            ),
            (
                "<strong>💰 Budget keuze:</strong> een relatief betaalbare hapjespan die voldoende "
                "kwaliteit en gebruiksmogelijkheden biedt zonder belangrijke concessies die de "
                "lage prijs verklaren."
            ),
            (
                "<strong>💎 Premium keuze:</strong> een model waarvan de hogere prijs gepaard gaat "
                "met aantoonbaar onderscheidende constructie, afwerking of technische "
                "gebruiksmogelijkheden."
            ),
        ],
        "outro": (
            "Een hoge prijs is op zichzelf geen reden voor een Premium keuze-badge en de "
            "goedkoopste hapjespan is niet automatisch onze Budget keuze."
        ),
    },

    "size_guide": {
        "title": "Welk formaat hapjespan heb ik nodig?",
        "intro": (
            "De juiste diameter hangt af van de hoeveelheid voedsel, de grootte van je huishouden "
            "en de diameter van je kookzone. De opgegeven diameter is doorgaans de maat aan de "
            "bovenrand. De vlakke bodem is vaak kleiner en bepaalt mede hoeveel ingrediënten "
            "tegelijk op het bakoppervlak passen."
        ),
        "sections": [
            {
                "h3": "Veelgebruikte formaten",
                "items": [
                    (
                        "<b>Ø 24 cm</b> – Een praktisch formaat voor kleinere huishoudens, sauzen "
                        "en compacte éénpansgerechten."
                    ),
                    (
                        "<b>Ø 28 cm</b> – Biedt doorgaans meer ruimte voor gezinsmaaltijden, "
                        "grotere porties en gerechten met veel ingrediënten, mits de inhoud en de "
                        "kookzone voldoende groot zijn."
                    ),
                ],
            },
            {
                "h3": "Waar moet je bij het formaat op letten?",
                "items": [
                    (
                        "<b>Bodemdiameter:</b> controleer of de diameter van de vlakke panbodem "
                        "aansluit op de kookzone. Vooral bij inductie is ook het "
                        "inductiecontactoppervlak van belang."
                    ),
                    (
                        "<b>Inhoud en randhoogte:</b> kijk naast de diameter naar de inhoud in "
                        "liters en de hoogte van de rand. Houd bij het roeren en sudderen "
                        "voldoende ruimte over om morsen te voorkomen."
                    ),
                    (
                        "<b>Gewicht en handgrepen:</b> houd rekening met het gewicht van een "
                        "gevulde pan, eventueel inclusief deksel. Een extra hulpgreep of twee "
                        "korte grepen kunnen het verplaatsen vergemakkelijken."
                    ),
                    (
                        "<b>Opbergruimte:</b> let ook op de totale afmetingen inclusief "
                        "handgreep, hulpgreep en eventueel deksel."
                    ),
                    (
                        "<b>Bereiding:</b> voor het bakken van meerdere ingrediënten is een ruim "
                        "vlak bakoppervlak handig. Voor sauzen, suddergerechten en "
                        "éénpansmaaltijden is ook de bruikbare inhoud belangrijk."
                    ),
                ],
            },
        ],
        "outro": (
            "<b>Praktische vuistregel:</b> kies een hapjespan die past bij je gebruikelijke "
            "porties en kookzone. Een grotere diameter betekent niet automatisch een groter vlak "
            "bakoppervlak of een evenredig grotere inhoud."
        ),
    },

    "why_choose": {
        "title": "Waarom kiezen voor een keramische hapjespan zonder PFAS?",
        "intro": (
            "PFAS is een verzamelnaam voor een grote groep chemische stoffen. Wie deze stoffen in "
            "een antiaanbaklaag wil vermijden, kan kiezen voor een hapjespan waarvan de fabrikant "
            "expliciet vermeldt dat de coating zonder PFAS wordt geproduceerd. In deze "
            "vergelijking nemen we alleen modellen op waarvan daarnaast voldoende is bevestigd "
            "dat het daadwerkelijk om een keramische antiaanbaklaag gaat."
        ),
        "bullets": [
            (
                "<strong>Bevestigde materiaalkeuze:</strong> de PFAS-vrije claim moet gelden voor "
                "het exacte model en de keramische antiaanbaklaag."
            ),
            (
                "<strong>Veelzijdig koken:</strong> een hapjespan combineert een vlak "
                "bakoppervlak met een hoge rand en is geschikt voor bakken, sauzen, sudderen en "
                "complete éénpansgerechten."
            ),
            (
                "<strong>Hoge rand:</strong> biedt extra inhoud en helpt morsen tijdens roeren en "
                "sudderen te beperken."
            ),
            (
                "<strong>Direct antiaanbakgemak:</strong> een keramische antiaanbaklaag kan het "
                "bakken van kwetsbare ingrediënten en het schoonmaken vergemakkelijken."
            ),
            (
                "<strong>Bereiden met een deksel:</strong> een deksel beperkt warmte- en "
                "vochtverlies tijdens het sudderen en langzaam garen. Niet ieder model wordt "
                "standaard met deksel geleverd."
            ),
            (
                "<strong>Verschillende constructies:</strong> keramische antiaanbaklagen worden "
                "gecombineerd met onder meer gesmeed of gegoten aluminium en meerlaagse "
                "RVS-constructies met een aluminium kern."
            ),
        ],
        "outro": (
            "Een PFAS-vrije keramische coating zegt op zichzelf niets over de totale kwaliteit "
            "van de hapjespan of de levensduur van de coating. Let daarom ook op inhoud, "
            "bodemconstructie, handgrepen, deksel, ovenbestendigheid en onderhoud. Keramische "
            "hapjespannen zijn vooral geschikt voor bereidingen op lage tot middelhoge "
            "temperatuur."
        ),
    },

    "tips": {
        "title": "Onderhoud van een keramische hapjespan",
        "intro": (
            "Keramische antiaanbaklagen zijn gebruikslagen en kunnen gevoelig zijn voor "
            "langdurige oververhitting, krassen en agressieve reiniging. De onderhoudsinstructies "
            "van de fabrikant blijven altijd leidend."
        ),
        "bullets": [
            (
                "Verwarm een lege hapjespan niet langdurig en gebruik voor het bakken bij "
                "voorkeur een lage tot middelhoge warmtestand."
            ),
            "Laat een hete pan eerst afkoelen voordat je deze met koud water reinigt.",
            (
                "Gebruik bij voorkeur houten of siliconen kookgerei, tenzij de fabrikant metalen "
                "kookgerei expliciet toestaat."
            ),
            "Verwijder aangekoekte resten met een zachte spons en een mild afwasmiddel.",
            (
                "Handwas is doorgaans de voorzichtigste keuze voor de coating, ook wanneer een "
                "fabrikant vaatwassergebruik toestaat."
            ),
            (
                "Gebruik bij voorkeur een kleine hoeveelheid geschikte olie of boter. Vermijd het "
                "inbranden van vetresten en volg de aanwijzingen van de fabrikant over het "
                "gebruik van oliesprays."
            ),
            "Gebruik een panbeschermer wanneer gecoate pannen op elkaar worden gestapeld.",
            (
                "Controleer voor gebruik in de oven de maximale temperatuur van de pan, "
                "handgrepen en eventueel het deksel afzonderlijk. Een ovenbestendige pan heeft "
                "niet automatisch een ovenbestendig deksel."
            ),
        ],
        "outro": (
            "Zorgvuldig gebruik kan slijtage beperken, maar iedere keramische antiaanbaklaag "
            "blijft onderhevig aan gebruik en veroudering."
        ),
    },

    "faq": {
        "title": "Veelgestelde vragen over PFAS-vrije keramische hapjespannen",
        "items": [
            {
                "q": "Hoe wordt de sterrenbeoordeling bepaald?",
                "a": (
                    "De beoordeling is een gewogen redactionele score. Bakresultaat en "
                    "temperatuurregeling tellen voor 25% mee, constructie en verwachte "
                    "duurzaamheid voor 25%, capaciteit, ontwerp en gebruiksgemak voor 20%, "
                    "reiniging en onderhoud voor 15% en prijs-kwaliteit voor 15%. De score is "
                    "geen gemiddelde van winkelreviews."
                ),
            },
            {
                "q": "Worden gebruikersreviews meegenomen in de beoordeling?",
                "a": (
                    "Ja, als aanvullende informatie. Een individuele positieve of negatieve "
                    "review bepaalt de score niet. Terugkerende, productspecifieke ervaringen "
                    "kunnen wel meewegen wanneer voldoende duidelijk is dat ze relevant zijn voor "
                    "het exacte product."
                ),
            },
            {
                "q": "Waarom krijgt niet ieder formaat een Budget- of Premium keuze?",
                "a": (
                    "Een badge wordt alleen toegekend wanneer binnen de actuele selectie een "
                    "duidelijke kandidaat aanwezig is. De goedkoopste hapjespan is niet "
                    "automatisch de Budget keuze en een hoge prijs is op zichzelf geen reden voor "
                    "een Premium keuze-badge."
                ),
            },
            {
                "q": "Wat betekent PFAS-vrij bij een hapjespan?",
                "a": (
                    "Het betekent dat de betreffende coating volgens de fabrikant zonder PFAS is "
                    "geproduceerd. Controleer altijd of deze claim geldt voor het exacte model en "
                    "niet alleen voor een andere productlijn of uitvoering."
                ),
            },
            {
                "q": "Is iedere keramische hapjespan automatisch PFAS-vrij?",
                "a": (
                    "Nee. Een keramische of mineraal klinkende productnaam is op zichzelf "
                    "onvoldoende bewijs. We nemen alleen modellen op waarvan voor het exacte "
                    "model voldoende is bevestigd dat de antiaanbaklaag keramisch is en zonder "
                    "PFAS wordt geproduceerd."
                ),
            },
            {
                "q": "Hoe presteert een keramische coating?",
                "a": (
                    "Een keramische coating kan goede antiaanbakeigenschappen bieden, vooral bij "
                    "lage tot middelhoge temperaturen. De prestaties verschillen per product en "
                    "kunnen afnemen door oververhitting, krassen of agressieve reiniging."
                ),
            },
            {
                "q": "Wat is een hybride RVS/keramisch bakoppervlak?",
                "a": (
                    "Bij een hybride bakoppervlak wordt een RVS-structuur gecombineerd met een "
                    "keramische antiaanbaklaag. Het bakgedrag kan verschillen van dat van een "
                    "volledig keramisch gecoate pan. De hybride constructie is op zichzelf geen "
                    "bewijs voor betere antiaanbakprestaties of een langere levensduur."
                ),
            },
            {
                "q": "Waar moet ik op letten bij inductie?",
                "a": (
                    "De hapjespannen in deze selectie hebben een inductiegeschikte vlakke bodem. "
                    "Controleer of de diameter van het inductiecontactoppervlak aansluit op de "
                    "gebruikte kookzone. De opgegeven diameter aan de bovenrand is daarvoor niet "
                    "voldoende."
                ),
            },
            {
                "q": "Welk formaat hapjespan heb ik nodig?",
                "a": (
                    "Een hapjespan van 24 cm is vaak praktisch voor kleinere porties en sauzen. "
                    "Een model van 28 cm biedt doorgaans meer ruimte voor gezinsmaaltijden en "
                    "grotere éénpansgerechten. Kijk naast de diameter ook naar de inhoud in "
                    "liters, randhoogte, bodemdiameter en het gewicht."
                ),
            },
            {
                "q": "Wat is het verschil tussen een hapjespan en een koekenpan?",
                "a": (
                    "Een hapjespan heeft doorgaans een hogere rand en wordt vaak met een deksel "
                    "geleverd. Daardoor is hij geschikt voor sauzen, sudderen en "
                    "éénpansgerechten. Een koekenpan heeft meestal een lagere, schuiner oplopende "
                    "rand, waardoor keren en verdampen eenvoudiger gaat."
                ),
            },
            {
                "q": "Wat is het verschil tussen een hapjespan en een sauteuse?",
                "a": (
                    "De benamingen worden niet door iedere fabrikant hetzelfde gebruikt. Een "
                    "hapjespan heeft meestal een vlakke bodem en een hoge rand. Een sauteuse "
                    "heeft vaak een afgeronde of schuin oplopende binnenzijde, wat roeren en "
                    "sauzen mengen kan vergemakkelijken. Kijk vooral naar de vorm, inhoud, "
                    "handgrepen en het eventuele deksel."
                ),
            },
            {
                "q": "Is een hapjespan met deksel handig?",
                "a": (
                    "Ja. Een deksel beperkt warmte- en vochtverlies en is handig bij sudderen, "
                    "stoven en langzaam garen. Of de bereiding hierdoor sneller of "
                    "energiezuiniger wordt, hangt af van het gerecht en de gebruikte kookstand."
                ),
            },
            {
                "q": "Moet ik een keramische hapjespan voorverwarmen?",
                "a": (
                    "Een korte voorverwarming op lage tot middelhoge stand kan passend zijn, maar "
                    "laat de pan niet langdurig leeg heet worden. Volg de temperatuur- en "
                    "gebruiksinstructies van de fabrikant."
                ),
            },
            {
                "q": "Moet ik olie of boter gebruiken in een keramische hapjespan?",
                "a": (
                    "Een kleine hoeveelheid olie of boter kan helpen bij het bakken en bij de "
                    "smaak. Gebruik niet meer dan nodig en stem het gekozen vet af op de "
                    "bereiding en temperatuur. Volg ook de instructies van de fabrikant."
                ),
            },
            {
                "q": "Hoe lang gaat een keramische coating mee?",
                "a": (
                    "Daarvoor bestaat geen betrouwbare vaste termijn. De levensduur hangt af van "
                    "de kwaliteit van de coating, gebruiksfrequentie, temperatuur, reiniging en "
                    "het gebruikte kookgerei."
                ),
            },
            {
                "q": "Waarom kan een keramische coating zijn antiaanbakeffect verliezen?",
                "a": (
                    "Mogelijke oorzaken zijn langdurige oververhitting, ingebrande voedsel- of "
                    "vetresten, krassen, agressieve reiniging en snelle temperatuurwisselingen. "
                    "Zorgvuldig gebruik kan slijtage beperken, maar iedere coating blijft een "
                    "gebruikslaag."
                ),
            },
            {
                "q": "Hoe maak ik een keramische hapjespan schoon?",
                "a": (
                    "Laat de pan eerst afkoelen en gebruik warm water, een mild afwasmiddel en "
                    "een zachte spons. Volg daarnaast de productspecifieke onderhoudsinstructies "
                    "van de fabrikant."
                ),
            },
            {
                "q": "Mag een keramische hapjespan in de vaatwasser?",
                "a": (
                    "Dat verschilt per model. Sommige fabrikanten staan vaatwassergebruik toe, "
                    "terwijl andere uitsluitend met de hand adviseren. Afwassen met de hand is "
                    "doorgaans de voorzichtigste keuze voor de antiaanbaklaag."
                ),
            },
            {
                "q": "Welk kookgerei gebruik ik in een keramische hapjespan?",
                "a": (
                    "Houten of siliconen kookgerei is doorgaans de voorzichtigste keuze voor de "
                    "coating. Gebruik metalen kookgerei alleen wanneer de fabrikant dit voor het "
                    "exacte model expliciet toestaat."
                ),
            },
            {
                "q": "Kan een keramische hapjespan in de oven?",
                "a": (
                    "Dat hangt af van het materiaal van de pan, de handgrepen en de maximale "
                    "temperatuur die de fabrikant opgeeft. Sommige modellen zijn niet "
                    "ovenbestendig, terwijl andere temperaturen van meer dan 200 °C aankunnen. "
                    "Controleer ook de afzonderlijke ovenbestendigheid van het deksel."
                ),
            },
        ],
    },
}
