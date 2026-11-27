BRICK = {
    "brick_num": 36,
    "brick_title": "Leptospirosis and Lymphatic Filariasis",
    "games": [
        {
            "slug": "lepto_fil_therapy",
            "title": "Treatment Agents for Leptospirosis and Filariasis",
            "subtitle": "Match each drug to what it treats, its role in therapy, and a mechanism or class note",
            "categories": ["Disease Treated", "Role in Therapy", "Mechanism or Class Note"],
            "data": {
                "Doxycycline": {
                    "Disease Treated": "Leptospirosis",
                    "Role in Therapy": "Drug of choice for both mild outpatient and severe hospitalized disease",
                    "Mechanism or Class Note": "Tetracycline that inhibits the 30S ribosomal subunit"
                },
                "Azithromycin": {
                    "Disease Treated": "Leptospirosis",
                    "Role in Therapy": "Alternative for outpatients with mild disease",
                    "Mechanism or Class Note": "Macrolide that inhibits the 50S ribosomal subunit"
                },
                "Ceftriaxone": {
                    "Disease Treated": "Leptospirosis",
                    "Role in Therapy": "Alternative for hospitalized patients with severe disease",
                    "Mechanism or Class Note": "Used, along with penicillin, when doxycycline is not chosen"
                },
                "Diethylcarbamazine (DEC)": {
                    "Disease Treated": "Lymphatic filariasis",
                    "Role in Therapy": "Preferred agent for early treatment",
                    "Mechanism or Class Note": "Piperazine derivative that is microfilaricidal and macrofilaricidal"
                },
                "Albendazole": {
                    "Disease Treated": "Lymphatic filariasis",
                    "Role in Therapy": "Alternative agent; given yearly for advanced disease",
                    "Mechanism or Class Note": "Paired with ivermectin to halt progression and reinfection"
                }
            }
        },
        {
            "slug": "wbancrofti_lifecycle",
            "images": {"Microfilariae": "pic_img/blpic-051.jpg"},
            "title": "Wuchereria bancrofti Life Cycle Stages",
            "subtitle": "Match each parasite stage to its location, form, and key detail",
            "categories": ["Location", "Form", "Key Detail"],
            "data": {
                "Microfilariae": {
                    "Location": "Human bloodstream, predominantly at night",
                    "Form": "Small larval roundworms shed by adult worms",
                    "Key Detail": "Nocturnal; ingested by a mosquito during a blood meal"
                },
                "Adult worms": {
                    "Location": "Human lymphatic vessels",
                    "Form": "Mature male and female worms",
                    "Key Detail": "Live 6-8 years and produce millions of microfilariae"
                },
                "Infective L3 larvae": {
                    "Location": "Enter the skin from a mosquito bite",
                    "Form": "Infective third-stage larvae",
                    "Key Detail": "Migrate to lymphatics and mature over 9-12 months"
                },
                "Larvae in the mosquito": {
                    "Location": "Mosquito midgut, thoracic muscles, then proboscis",
                    "Form": "Larvae developing after being ingested",
                    "Key Detail": "Develop further before infecting the next person bitten"
                }
            }
        },
        {
            "slug": "filariasis_phases",
            "title": "Clinical Phases of Lymphatic Filariasis",
            "subtitle": "Match each presentation to its timing, key features, and a notable detail",
            "categories": ["Timing", "Key Features", "Notable Detail"],
            "data": {
                "Asymptomatic infection": {
                    "Timing": "Months to years after infection",
                    "Key Features": "No clinical symptoms despite ongoing infection",
                    "Notable Detail": "Most infected individuals; favored by higher IL-10 and TGF-beta"
                },
                "Acute phase": {
                    "Timing": "Generally 9-12 months following infection",
                    "Key Features": "Fever, lymphangitis, and lymphadenitis",
                    "Notable Detail": "Tender, swollen nodes most often in the groin and axilla"
                },
                "Tropical pulmonary eosinophilia": {
                    "Timing": "Acute-phase hypersensitivity reaction",
                    "Key Features": "Asthma-like cough, wheezing, and shortness of breath",
                    "Notable Detail": "Eosinophilia and elevated IgE from reaction to microfilariae"
                },
                "Chronic phase": {
                    "Timing": "Following repeated infections",
                    "Key Features": "Lymphedema, elephantiasis, and hydrocele",
                    "Notable Detail": "Impaired lymphatic drainage predisposes to cellulitis"
                }
            }
        },
        {
            "slug": "lepto_fil_diagnosis",
            "title": "Diagnosing Leptospirosis and Filariasis",
            "subtitle": "Match each diagnostic method to what it detects, the sample or timing, and a key point",
            "categories": ["What It Detects", "Sample or Timing", "Key Point"],
            "data": {
                "PCR (nucleic acid amplification)": {
                    "What It Detects": "Leptospira nucleic acid",
                    "Sample or Timing": "Blood or urine sample",
                    "Key Point": "Preferred confirmatory test since serology is limited and culture is difficult"
                },
                "Nighttime Giemsa blood smear": {
                    "What It Detects": "Microfilariae of W. bancrofti",
                    "Sample or Timing": "Blood drawn between 10 PM and 2 AM",
                    "Key Point": "Timing reflects the nocturnal periodicity of microfilariae"
                },
                "Antigen detection test": {
                    "What It Detects": "Circulating W. bancrofti antigen",
                    "Sample or Timing": "Sample collected any time of day",
                    "Key Point": "Antigens circulate throughout the day, so night sampling is unneeded"
                },
                "Paired antibody titers": {
                    "What It Detects": "Rising IgM and IgG antibodies to Leptospira",
                    "Sample or Timing": "Acute and convalescent serum",
                    "Key Point": "Titers can take up to 2 weeks to rise after exposure"
                },
                "Scrotal ultrasound": {
                    "What It Detects": "Moving adult worms within a hydrocele",
                    "Sample or Timing": "Scrotal imaging",
                    "Key Point": "Reveals the characteristic filarial dance sign"
                }
            }
        }
    ]
}
