BRICK = {
    "brick_num": 23,
    "brick_title": "Genetic Thrombotic Disorders",
    "games": [
        {
            "slug": "four_thrombophilias",
            "title": "The Four Genetic Thrombophilias",
            "subtitle": "Match each inherited thrombotic disorder to its molecular defect, clotting mechanism, and epidemiology",
            "categories": ["Molecular Defect", "How It Causes Clotting", "Epidemiology / Inheritance"],
            "data": {
                "Factor V Leiden": {
                    "Molecular Defect": "Arginine-to-glutamine substitution in the factor V gene",
                    "How It Causes Clotting": "Mutant factor V resists cleavage/inactivation by protein C",
                    "Epidemiology / Inheritance": "Most common; 40-50% of unexplained thrombosis, White/European ancestry"
                },
                "Prothrombin G20210A": {
                    "Molecular Defect": "Guanine-to-adenine point mutation at position 20210",
                    "How It Causes Clotting": "Overproduction of factor II yields more thrombin",
                    "Epidemiology / Inheritance": "Second most common; autosomal dominant, Northern European descent"
                },
                "Protein C or S Deficiency": {
                    "Molecular Defect": "Mutation reducing protein C or its cofactor protein S",
                    "How It Causes Clotting": "Failure to inactivate factors Va and VIIIa",
                    "Epidemiology / Inheritance": "Inherited or acquired; homozygotes prone to purpura fulminans"
                },
                "Antithrombin Deficiency": {
                    "Molecular Defect": "Varied mutations in the antithrombin gene, not a single one",
                    "How It Causes Clotting": "Reduced inhibition of thrombin and factors Xa, IXa, XIa",
                    "Epidemiology / Inheritance": "Autosomal dominant; low or defective antithrombin"
                }
            }
        },
        {
            "slug": "natural_anticoagulants",
            "title": "Anticoagulants and Their Targets",
            "subtitle": "Match each natural or drug anticoagulant to its type, molecular action, and clinical consequence",
            "categories": ["Type", "Action / Target", "Clinical Consequence"],
            "data": {
                "Activated Protein C": {
                    "Type": "Natural anticoagulant enzyme",
                    "Action / Target": "Directly inactivates factors Va and VIIIa",
                    "Clinical Consequence": "Deficiency causes recurrent DVT and warfarin skin necrosis"
                },
                "Protein S": {
                    "Type": "Natural cofactor protein",
                    "Action / Target": "Serves as cofactor enabling protein C function",
                    "Clinical Consequence": "Deficiency impairs protein C and promotes clotting"
                },
                "Antithrombin": {
                    "Type": "Natural enzyme inhibitor",
                    "Action / Target": "Inhibits thrombin (IIa) plus factors VIIa, IXa, Xa, XIa, XIIa",
                    "Clinical Consequence": "Deficiency produces heparin resistance"
                },
                "Heparin": {
                    "Type": "Parenteral anticoagulant drug",
                    "Action / Target": "Binds antithrombin, boosting its affinity for thrombin and factor X",
                    "Clinical Consequence": "Higher doses needed when antithrombin is low"
                },
                "Warfarin": {
                    "Type": "Oral anticoagulant drug",
                    "Action / Target": "Blocks vitamin K-dependent factors II, VII, IX, X and proteins C, S",
                    "Clinical Consequence": "Transient hypercoagulability; skin necrosis in protein C deficiency"
                }
            }
        },
        {
            "slug": "diagnostic_workup",
            "title": "Diagnosing Genetic Thrombophilia",
            "subtitle": "Match each disorder to its confirmatory test, the test type, and the presentation that should trigger workup",
            "categories": ["Confirmatory Test", "Test Type", "Presentation That Triggers Workup"],
            "data": {
                "Factor V Leiden": {
                    "Confirmatory Test": "Genetic testing or activated protein C resistance assay",
                    "Test Type": "Genetic or functional assay",
                    "Presentation That Triggers Workup": "Young patient with recurrent unprovoked DVT"
                },
                "Prothrombin Gene Mutation": {
                    "Confirmatory Test": "Factor II gene analysis",
                    "Test Type": "Genetic testing",
                    "Presentation That Triggers Workup": "Thrombosis with a strong family history of clots"
                },
                "Protein C or S Deficiency": {
                    "Confirmatory Test": "Protein C or S levels or activity",
                    "Test Type": "Serum protein assay",
                    "Presentation That Triggers Workup": "Skin necrosis after starting warfarin"
                },
                "Antithrombin Deficiency": {
                    "Confirmatory Test": "AT-heparin cofactor assay",
                    "Test Type": "Functional plasma assay",
                    "Presentation That Triggers Workup": "Needing unusually high heparin doses"
                }
            }
        },
        {
            "slug": "presentations_complications",
            "images": {"Deep Vein Thrombosis": "pic_img/repic-472.jpg", "Pulmonary Embolism": "pic_img/repic-361.jpg"},
            "title": "Presentations and Complications",
            "subtitle": "Match each thrombotic manifestation to its site, key feature, and clinical note",
            "categories": ["Site", "Key Feature", "Clinical Note"],
            "data": {
                "Deep Vein Thrombosis": {
                    "Site": "Deep veins of the leg",
                    "Key Feature": "Unilateral leg or calf swelling and tenderness",
                    "Clinical Note": "Most common presentation; treat with LMW heparin bridged to warfarin"
                },
                "Pulmonary Embolism": {
                    "Site": "Lung (pulmonary) vasculature",
                    "Key Feature": "Dyspnea and chest pain",
                    "Clinical Note": "Embolus travels to the lung from a leg DVT"
                },
                "Warfarin-Induced Skin Necrosis": {
                    "Site": "Skin and subcutaneous tissue",
                    "Key Feature": "Painful erythematous lesions and bullae progressing to necrosis",
                    "Clinical Note": "Seen in protein C deficiency; protein C has a short half-life"
                },
                "Purpura Fulminans": {
                    "Site": "Widespread cutaneous microvasculature",
                    "Key Feature": "Sudden-onset hemorrhagic necrosis and infarction",
                    "Clinical Note": "Protein C or S deficiency; often with disseminated intravascular coagulation"
                },
                "Unusual-Site Thrombosis": {
                    "Site": "Cerebral, mesenteric, or portal veins",
                    "Key Feature": "Thrombi outside the typical deep leg veins",
                    "Clinical Note": "Raises suspicion for an underlying genetic thrombophilia"
                }
            }
        }
    ]
}
