BRICK = {
    "brick_num": 13,
    "brick_title": "Glucose-6-Phosphate Dehydrogenase and Pyruvate Kinase Deficiencies",
    "games": [
        {
            "slug": "antioxidant_pathway",
            "title": "The G6PD Antioxidant Pathway",
            "subtitle": "Match each molecule to its normal role, what G6PD deficiency does to it, and the consequence",
            "categories": ["Normal Role", "Effect of G6PD Deficiency", "Consequence"],
            "data": {
                "G6PD (enzyme)": {
                    "Normal Role": "Converts glucose-6-phosphate to 6-phosphogluconate, generating NADPH",
                    "Effect of G6PD Deficiency": "Complete or partial absence of enzyme activity",
                    "Consequence": "Insufficient NADPH produced during oxidative stress"
                },
                "NADPH": {
                    "Normal Role": "Reducing power that regenerates glutathione to its reduced state",
                    "Effect of G6PD Deficiency": "Levels fall because G6PD no longer makes it",
                    "Consequence": "Glutathione cannot be kept reduced"
                },
                "Reduced glutathione (2 GSH)": {
                    "Normal Role": "Antioxidant that detoxifies hydrogen peroxide into water",
                    "Effect of G6PD Deficiency": "Decreased amount available in the red cell",
                    "Consequence": "Red cells left vulnerable to oxidative injury"
                },
                "Hydrogen peroxide / free radicals": {
                    "Normal Role": "Oxidizing molecules steadily produced in red blood cells",
                    "Effect of G6PD Deficiency": "Accumulate unchecked during oxidative stress",
                    "Consequence": "Oxidative membrane damage and hemolysis"
                }
            }
        },
        {
            "slug": "rbc_morphology",
            "images": {"Heinz bodies": "pic_img/bopic-019.jpg"},
            "title": "Red Cell Morphology in Enzyme Deficiencies",
            "subtitle": "Match each finding to what it is, how it forms, and its detection or association",
            "categories": ["What It Is", "How It Forms", "Detection / Association"],
            "data": {
                "Heinz bodies": {
                    "What It Is": "Intracellular inclusions of denatured, clumped globin",
                    "How It Forms": "Oxidation dissociates hemoglobin and denatured globin sticks to the inner membrane",
                    "Detection / Association": "Visualized with vital (supravital) stains"
                },
                "Bite cells": {
                    "What It Is": "Red cells with a scooped-out bitten-off edge",
                    "How It Forms": "Splenic macrophages engulf and remove the membrane holding a Heinz body",
                    "Detection / Association": "Seen on Wright-Giemsa smear during a hemolytic episode"
                },
                "Spherocytes": {
                    "What It Is": "Small round red cells with reduced membrane and flexibility",
                    "How It Forms": "Circulating bite cells become less deformed and more rounded",
                    "Detection / Association": "Also seen in autoimmune hemolytic anemia and hereditary spherocytosis"
                },
                "Echinocytes (burr cells)": {
                    "What It Is": "Red cells with short, evenly spaced surface projections",
                    "How It Forms": "Nonspecific change from lack of ATP in the red cell",
                    "Detection / Association": "May be present in pyruvate kinase deficiency"
                }
            }
        },
        {
            "slug": "triggers_management",
            "title": "Triggers and Management of G6PD Deficiency",
            "subtitle": "Match each item to its category, examples, and clinical note",
            "categories": ["Category", "Examples", "Clinical Note"],
            "data": {
                "Fava beans": {
                    "Category": "Dietary oxidant trigger",
                    "Examples": "Fava (broad) beans, common in Mediterranean countries",
                    "Clinical Note": "Classic precipitant of a hemolytic crisis"
                },
                "Oxidant drugs": {
                    "Category": "Medication triggers",
                    "Examples": "Sulfonamides, dapsone, primaquine, nitrofurantoin, aspirin, rasburicase",
                    "Clinical Note": "Should be avoided in known deficiency"
                },
                "Infections": {
                    "Category": "Infectious trigger",
                    "Examples": "Parvovirus B19 and other infections",
                    "Clinical Note": "Cause oxidation and hemolysis and impair marrow RBC production"
                },
                "Trigger avoidance": {
                    "Category": "First-line management",
                    "Examples": "Avoiding oxidizing foods and drugs",
                    "Clinical Note": "Easiest, most practical treatment; prevents crises"
                },
                "RBC transfusion": {
                    "Category": "Acute treatment",
                    "Examples": "Transfusion of packed red blood cells",
                    "Clinical Note": "Reserved for dangerously low hemoglobin levels"
                },
                "IV or oral fluids": {
                    "Category": "Supportive care",
                    "Examples": "Volume repletion during hemoglobinuria",
                    "Clinical Note": "Prevents nephrotoxic effects of filtered hemoglobin"
                }
            }
        },
        {
            "slug": "g6pd_vs_pk",
            "title": "G6PD versus Pyruvate Kinase Deficiency",
            "subtitle": "Match each feature to how it appears in each disorder",
            "categories": ["G6PD Deficiency", "Pyruvate Kinase Deficiency"],
            "data": {
                "Inheritance pattern": {
                    "G6PD Deficiency": "X-linked recessive; males usually affected, females carriers",
                    "Pyruvate Kinase Deficiency": "Autosomal recessive"
                },
                "Role of the deficient enzyme": {
                    "G6PD Deficiency": "Generates NADPH to keep glutathione reduced",
                    "Pyruvate Kinase Deficiency": "Catalyzes the final step of glycolysis to make ATP"
                },
                "Main site of hemolysis": {
                    "G6PD Deficiency": "Mainly intravascular (within blood vessels)",
                    "Pyruvate Kinase Deficiency": "Mainly extravascular (splenic macrophages)"
                },
                "Characteristic RBC finding": {
                    "G6PD Deficiency": "Heinz bodies and bite cells",
                    "Pyruvate Kinase Deficiency": "No characteristic finding; echinocytes may appear"
                },
                "Typical population": {
                    "G6PD Deficiency": "Mediterranean, African, and tropical descent",
                    "Pyruvate Kinase Deficiency": "Northern European descent"
                },
                "Typical presentation": {
                    "G6PD Deficiency": "Episodic hemolysis hours after oxidant exposure",
                    "Pyruvate Kinase Deficiency": "Variable chronic hemolysis, may present at birth"
                }
            }
        }
    ]
}
