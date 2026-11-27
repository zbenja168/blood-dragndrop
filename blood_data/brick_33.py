BRICK = {
    "brick_num": 33,
    "brick_title": "Benign Leukocytosis",
    "games": [
        {
            "slug": "normal_wbc_differential",
            "images": {"Neutrophils": "pic_img/impic-099.jpg"},
            "title": "Normal Adult WBC Differential",
            "subtitle": "Match each white blood cell to its normal percentage, absolute count, and threshold for benign elevation",
            "categories": ["Normal Percentage", "Normal Absolute Count", "Elevation Threshold"],
            "data": {
                "Neutrophils": {
                    "Normal Percentage": "57%-67% of total WBCs (largest fraction)",
                    "Normal Absolute Count": "2500-7400 cells/mm3",
                    "Elevation Threshold": "Neutrophilia when >7700/mm3"
                },
                "Lymphocytes": {
                    "Normal Percentage": "25%-33% of total WBCs",
                    "Normal Absolute Count": "1125-3630 cells/mm3",
                    "Elevation Threshold": "Lymphocytosis when >4000/mm3"
                },
                "Monocytes": {
                    "Normal Percentage": "3%-7% of total WBCs",
                    "Normal Absolute Count": "135-770 cells/mm3",
                    "Elevation Threshold": "Monocytosis when >800/mm3"
                },
                "Eosinophils": {
                    "Normal Percentage": "1%-3% of total WBCs",
                    "Normal Absolute Count": "45-330 cells/mm3",
                    "Elevation Threshold": "Eosinophilia when >500/mm3"
                },
                "Basophils": {
                    "Normal Percentage": "<1% of total WBCs (smallest fraction)",
                    "Normal Absolute Count": "<110 cells/mm3",
                    "Elevation Threshold": "Basophilia when >300/mm3"
                }
            }
        },
        {
            "slug": "benign_leukocytosis_types",
            "title": "Types of Benign Leukocytosis",
            "subtitle": "Match each benign leukocytosis to the cell that rises, a typical cause, and a distinguishing note",
            "categories": ["Cell Increased", "Typical Cause", "Distinguishing Note"],
            "data": {
                "Neutrophilia": {
                    "Cell Increased": "Neutrophils",
                    "Typical Cause": "Bacterial infection or inflammation",
                    "Distinguishing Note": "Steroids and stress raise it via demargination"
                },
                "Lymphocytosis": {
                    "Cell Increased": "Lymphocytes",
                    "Typical Cause": "Viral infection such as Epstein-Barr virus",
                    "Distinguishing Note": "May show reactive Downey cells"
                },
                "Eosinophilia": {
                    "Cell Increased": "Eosinophils",
                    "Typical Cause": "Allergies, asthma, or parasitic worm infection",
                    "Distinguishing Note": "Classic clue to helminthic infection"
                },
                "Monocytosis": {
                    "Cell Increased": "Monocytes",
                    "Typical Cause": "Nonspecific; same causes as neutrophilia",
                    "Distinguishing Note": "Rises with most conditions that raise neutrophils"
                },
                "Basophilia": {
                    "Cell Increased": "Basophils",
                    "Typical Cause": "Hypothyroidism, allergies, or influenza/TB",
                    "Distinguishing Note": "Least common; classic in CML and polycythemia vera"
                }
            }
        },
        {
            "slug": "neutrophil_morphology_forms",
            "title": "Neutrophil Toxic Changes and Immature Forms",
            "subtitle": "Match each neutrophil finding to what you see, what it is made of, and its clinical association",
            "categories": ["What You See", "Composition / Cells Present", "Clinical Association"],
            "data": {
                "Toxic granulation": {
                    "What You See": "Dark cytoplasmic granules staining like the nucleus",
                    "Composition / Cells Present": "Increased primary granules with peroxidases and hydrolases",
                    "Clinical Association": "Bacterial infection"
                },
                "Cytoplasmic vacuolization": {
                    "What You See": "Small clear bubbles in the cytoplasm",
                    "Composition / Cells Present": "Membrane-bound vesicles from lysosome degranulation",
                    "Clinical Association": "Sepsis with widespread pathogen destruction"
                },
                "Dohle bodies": {
                    "What You See": "Blue-gray inclusions at the periphery of the cell",
                    "Composition / Cells Present": "Ribosomes and remnants of rough endoplasmic reticulum",
                    "Clinical Association": "Bacterial infection, burns, trauma, pregnancy"
                },
                "Leukemoid reaction": {
                    "What You See": "Left shift with immature neutrophils in the blood",
                    "Composition / Cells Present": "Bands, metamyelocytes, and myelocytes",
                    "Clinical Association": "Severe infection or inflammation, not cancer"
                },
                "Leukoerythroblastic reaction": {
                    "What You See": "Immature neutrophils alongside nucleated red cells",
                    "Composition / Cells Present": "Immature myeloid cells plus nucleated RBCs",
                    "Clinical Association": "Severe anemia or marrow infiltration/fibrosis"
                }
            }
        },
        {
            "slug": "benign_lymphocytosis_causes",
            "title": "Causes of Benign Lymphocytosis",
            "subtitle": "Match each cause to the lymphocyte appearance, the agent, and a clinical clue",
            "categories": ["Lymphocyte Appearance", "Cause / Agent", "Clinical Clue"],
            "data": {
                "Infectious lymphocytosis": {
                    "Lymphocyte Appearance": "Normal-appearing lymphocytes",
                    "Cause / Agent": "Enteroviruses (coxsackie, echovirus) in children",
                    "Clinical Clue": "Can drive counts up to 100,000/mm3"
                },
                "Infectious mononucleosis": {
                    "Lymphocyte Appearance": "Reactive Downey type II cells, fried-egg look",
                    "Cause / Agent": "Epstein-Barr virus",
                    "Clinical Clue": "Cells mold around adjacent red blood cells"
                },
                "Whooping cough": {
                    "Lymphocyte Appearance": "Normal-appearing lymphocytes",
                    "Cause / Agent": "Bordetella pertussis",
                    "Clinical Clue": "Bacterial cause of lymphocytosis"
                },
                "Transient stress lymphocytosis": {
                    "Lymphocyte Appearance": "Normal-appearing lymphocytes",
                    "Cause / Agent": "Acute stress in adults, eg after cardiac arrest",
                    "Clinical Clue": "Short-lived and self-limited"
                },
                "DRESS syndrome": {
                    "Lymphocyte Appearance": "Reactive lymphocytes",
                    "Cause / Agent": "Drugs: carbamazepine, phenytoin, allopurinol, sulfa",
                    "Clinical Clue": "Fever, rash, and eosinophilia"
                }
            }
        }
    ]
}
