BRICK = {
    "brick_num": 3,
    "brick_title": "Red Blood Cell Laboratory Tests",
    "games": [
        {
            "slug": "rbc_indices",
            "title": "RBC Indices on the CBC",
            "subtitle": "Match each red blood cell index to what it measures, its reference range, and its related descriptor",
            "categories": ["What It Measures", "Reference Range", "Related Descriptor"],
            "data": {
                "Red blood cell (RBC) count": {
                    "What It Measures": "Number of RBCs in the blood",
                    "Reference Range": "Males 4.3-5.9 x10^12/L; females 3.5-5.5 x10^12/L",
                    "Related Descriptor": "Low in anemia, high in erythrocytosis"
                },
                "Hemoglobin (Hgb)": {
                    "What It Measures": "Concentration of hemoglobin in the blood",
                    "Reference Range": "Males 14-18 g/dL; females 12-16 g/dL",
                    "Related Descriptor": "Chief value used to diagnose anemia"
                },
                "Mean cell volume (MCV)": {
                    "What It Measures": "Average volume (size) of the RBCs",
                    "Reference Range": "80-100 fL",
                    "Related Descriptor": "Microcytic, normocytic, or macrocytic"
                },
                "Mean cell hemoglobin concentration (MCHC)": {
                    "What It Measures": "Average concentration of Hgb per RBC",
                    "Reference Range": "32-36 g/dL",
                    "Related Descriptor": "Hypochromic, normochromic, or hyperchromic"
                },
                "Red blood cell distribution width (RDW)": {
                    "What It Measures": "Variability of the MCV (spread of RBC sizes)",
                    "Reference Range": "12-15%",
                    "Related Descriptor": "Elevated with anisocytosis"
                },
                "Mean cell hemoglobin (MCH)": {
                    "What It Measures": "Average weight of hemoglobin per RBC",
                    "Reference Range": "27-31 pg/cell",
                    "Related Descriptor": "Amount of Hgb carried by each cell"
                }
            }
        },
        {
            "slug": "abnormal_rbc_shapes",
            "title": "Abnormal RBC Shapes",
            "subtitle": "Match each abnormally shaped red cell to its alternate name, its look on the smear, and its classic cause",
            "categories": ["Alternate Name", "Appearance on Smear", "Classic Cause"],
            "data": {
                "Acanthocyte": {
                    "Alternate Name": "Spur cell",
                    "Appearance on Smear": "Irregular, unevenly spaced spiny projections",
                    "Classic Cause": "Liver disease"
                },
                "Echinocyte": {
                    "Alternate Name": "Burr cell",
                    "Appearance on Smear": "Uniform short blunt spicules around the rim",
                    "Classic Cause": "Blood smear artifact, kidney disease"
                },
                "Codocyte": {
                    "Alternate Name": "Target cell",
                    "Appearance on Smear": "Central bullseye of hemoglobin",
                    "Classic Cause": "Thalassemia, liver disease, iron deficiency"
                },
                "Dacrocyte": {
                    "Alternate Name": "Teardrop cell",
                    "Appearance on Smear": "Teardrop or pear shape with one pointed end",
                    "Classic Cause": "Chronic myelofibrosis, marrow-occupying lesions"
                }
            }
        },
        {
            "slug": "rbc_inclusions",
            "images": {"Howell-Jolly body": "pic_img/blpic-031.jpg", "Plasmodium organisms": "pic_img/blpic-067.jpg"},
            "title": "RBC Inclusions",
            "subtitle": "Match each red cell inclusion to what it is made of, how it looks, and the condition it points to",
            "categories": ["What It Is", "Appearance on Smear", "Associated Condition"],
            "data": {
                "Basophilic stippling": {
                    "What It Is": "Aggregated ribosomal RNA",
                    "Appearance on Smear": "Diffuse fine blue granules throughout the cell",
                    "Associated Condition": "Lead poisoning, thalassemia"
                },
                "Howell-Jolly body": {
                    "What It Is": "Residual nuclear DNA remnant",
                    "Appearance on Smear": "Single round dark-blue dot",
                    "Associated Condition": "Post-splenectomy / asplenia"
                },
                "Pappenheimer bodies": {
                    "What It Is": "Iron-containing (siderotic) granules",
                    "Appearance on Smear": "Small blue-purple clusters near the cell edge",
                    "Associated Condition": "Sideroblastic anemia"
                },
                "Plasmodium organisms": {
                    "What It Is": "Intracellular malarial parasites",
                    "Appearance on Smear": "Ring forms inside the red cell",
                    "Associated Condition": "Malaria"
                }
            }
        },
        {
            "slug": "hgb_electrophoresis_patterns",
            "title": "Hemoglobin Electrophoresis Patterns",
            "subtitle": "Match each electrophoresis result to the hemoglobins present, the clinical status, and the interpretation",
            "categories": ["Hemoglobins Present", "Clinical Status", "Interpretation"],
            "data": {
                "AA pattern": {
                    "Hemoglobins Present": "Hemoglobin A only",
                    "Clinical Status": "Normal, unaffected",
                    "Interpretation": "Normal adult"
                },
                "AF pattern": {
                    "Hemoglobins Present": "Hemoglobin A and hemoglobin F",
                    "Clinical Status": "Normal, unaffected",
                    "Interpretation": "Normal newborn"
                },
                "AS pattern": {
                    "Hemoglobins Present": "Hemoglobin A and hemoglobin S",
                    "Clinical Status": "Asymptomatic carrier",
                    "Interpretation": "Sickle cell trait"
                },
                "SS pattern": {
                    "Hemoglobins Present": "Hemoglobin S only",
                    "Clinical Status": "Symptomatic disease",
                    "Interpretation": "Sickle cell disease"
                },
                "AC pattern": {
                    "Hemoglobins Present": "Hemoglobin A and hemoglobin C",
                    "Clinical Status": "Asymptomatic carrier",
                    "Interpretation": "Hemoglobin C trait"
                },
                "SC pattern": {
                    "Hemoglobins Present": "Hemoglobin S and hemoglobin C",
                    "Clinical Status": "Symptomatic disease",
                    "Interpretation": "Hemoglobin SC disease"
                }
            }
        }
    ]
}
