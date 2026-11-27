BRICK = {
    "brick_num": 40,
    "brick_title": "B-Cell Non-Hodgkin Lymphomas (Part 1 of 2)",
    "games": [
        {
            "slug": "four_low_grade_nhls",
            "title": "Four Low-Grade B-Cell NHLs",
            "subtitle": "Match each low-grade non-Hodgkin lymphoma to its cell/immunophenotype, presentation, and first-line treatment",
            "categories": ["Cell of Origin / Immunophenotype", "Classic Presentation", "First-Line Treatment"],
            "data": {
                "CLL/SLL": {
                    "Cell of Origin / Immunophenotype": "Mature B cells expressing CD5 and CD23",
                    "Classic Presentation": "Absolute lymphocytosis, often asymptomatic, may have lymphadenopathy",
                    "First-Line Treatment": "Observation early; ibrutinib (BTK inhibitor) if active"
                },
                "Follicular lymphoma": {
                    "Cell of Origin / Immunophenotype": "Germinal-center B cells that are CD10 positive",
                    "Classic Presentation": "Slowly progressive lymphadenopathy, usually high stage at diagnosis",
                    "First-Line Treatment": "Radiation early; R-CVP for stage II and above"
                },
                "MALT lymphoma": {
                    "Cell of Origin / Immunophenotype": "Marginal-zone B cells, CD5-negative and CD10-negative",
                    "Classic Presentation": "Extranodal gastric symptoms with reflux and GI bleeding",
                    "First-Line Treatment": "Eradication of Helicobacter pylori with antibiotics"
                },
                "Hairy cell leukemia": {
                    "Cell of Origin / Immunophenotype": "Memory B cells carrying a BRAF mutation",
                    "Classic Presentation": "Pancytopenia and splenomegaly without lymphadenopathy",
                    "First-Line Treatment": "Purine analogs cladribine or pentostatin"
                }
            }
        },
        {
            "slug": "rcvp_chemo_agents",
            "title": "R-CVP Chemotherapy Agents",
            "subtitle": "Match each drug in the follicular lymphoma regimen to its class, mechanism, and signature toxicity",
            "categories": ["Drug Class", "Mechanism", "Signature Toxicity"],
            "data": {
                "Rituximab": {
                    "Drug Class": "Monoclonal antibody",
                    "Mechanism": "Binds CD20 antigen to activate B-cell cytotoxicity",
                    "Signature Toxicity": "Infusion reactions and fever (>25%)"
                },
                "Cyclophosphamide": {
                    "Drug Class": "Alkylating agent",
                    "Mechanism": "Interferes with DNA/RNA replication",
                    "Signature Toxicity": "Hemorrhagic cystitis (reduced with Mesna) and SIADH"
                },
                "Vincristine": {
                    "Drug Class": "Vinca alkaloid",
                    "Mechanism": "Inhibits microtubule function",
                    "Signature Toxicity": "Dose-related peripheral neuropathy with paresthesia"
                },
                "Prednisolone": {
                    "Drug Class": "Glucocorticoid",
                    "Mechanism": "Anti-inflammatory and lymphotoxic steroid action",
                    "Signature Toxicity": "Fractures, osteonecrosis, and mood problems"
                }
            }
        },
        {
            "slug": "signature_pathology_findings",
            "images": {"Smudge cells": "pic_img/blpic-056.jpg"},
            "title": "Signature Pathology Findings",
            "subtitle": "Match each hallmark morphologic finding to where it is seen and its significance",
            "categories": ["Signature Finding", "Where It Is Seen", "Significance"],
            "data": {
                "Smudge cells": {
                    "Signature Finding": "Smudge cells",
                    "Where It Is Seen": "Peripheral blood smear in CLL/SLL",
                    "Significance": "Crush artifact of fragile lymphocytes during slide prep"
                },
                "Centrocytes and centroblasts": {
                    "Signature Finding": "Centrocytes and centroblasts",
                    "Where It Is Seen": "Nodules within lymph nodes in follicular lymphoma",
                    "Significance": "Neoplastic follicles that lack surrounding mantle zones"
                },
                "Lymphoepithelial lesion": {
                    "Signature Finding": "Lymphoepithelial lesion",
                    "Where It Is Seen": "Gastric glandular mucosa in MALT lymphoma",
                    "Significance": "Lymphoma cells invading glandular epithelium"
                },
                "Hairy cells": {
                    "Signature Finding": "Hairy cells",
                    "Where It Is Seen": "Blood and bone marrow in hairy cell leukemia",
                    "Significance": "Mononuclear cells with fluffy cytoplasm and hairy projections"
                }
            }
        },
        {
            "slug": "nhl_staging",
            "title": "Non-Hodgkin Lymphoma Staging",
            "subtitle": "Match each NHL stage to its nodal involvement, relationship to the diaphragm, and extranodal spread",
            "categories": ["Nodal Involvement", "Relationship to Diaphragm", "Extranodal Organ Spread"],
            "data": {
                "Stage I": {
                    "Nodal Involvement": "Single lymph node region or single organ",
                    "Relationship to Diaphragm": "Confined to a single site",
                    "Extranodal Organ Spread": "None (localized, better prognosis)"
                },
                "Stage II": {
                    "Nodal Involvement": "Two or more lymph node regions",
                    "Relationship to Diaphragm": "All on the same side of the diaphragm",
                    "Extranodal Organ Spread": "None (localized, better prognosis)"
                },
                "Stage III": {
                    "Nodal Involvement": "Two or more lymph node regions",
                    "Relationship to Diaphragm": "Both above and below the diaphragm",
                    "Extranodal Organ Spread": "Advanced disease without widespread organs"
                },
                "Stage IV": {
                    "Nodal Involvement": "Widespread, multiple lymph node regions",
                    "Relationship to Diaphragm": "Both sides of the diaphragm",
                    "Extranodal Organ Spread": "Multiple organs involved (worse prognosis)"
                }
            }
        }
    ]
}
