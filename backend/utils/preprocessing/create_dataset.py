import pandas as pd
import os

# ------------------------------------------------------------------
# Output path (same name, inside data folder)
# ------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "data",
    "CoreDatasets",
    "KnowledgeDataset"
)
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "disease_concept_knowledge_dataset_COMPLETE.csv"
)
# ------------------------------------------------------------------
# Knowledge base 
# ------------------------------------------------------------------
# Structure:
# disease -> concept -> {content, source, url}
# ------------------------------------------------------------------

KB = {
  "Asthma": {
    "definition": {
      "content": "Asthma is a chronic inflammatory disease of the airways characterized by reversible airflow obstruction and bronchial hyperresponsiveness. Inflammation causes airway narrowing, increased mucus secretion, and episodic breathing difficulty.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/asthma.html"
    },
    "causes": {
      "content": "Asthma develops due to a combination of genetic susceptibility and environmental triggers. Common causes include allergens, air pollution, respiratory infections, occupational irritants, and tobacco smoke, which provoke airway inflammation and bronchoconstriction.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/asthma/symptoms-causes"
    },
    "symptoms": {
      "content": "Typical symptoms include wheezing, shortness of breath, chest tightness, and coughing, often worse at night or early morning. Symptom severity varies and may worsen during exercise or exposure to triggers.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/asthma/"
    },
    "diagnosis": {
      "content": "Asthma is diagnosed through clinical history and lung function tests such as spirometry. Reversibility of airflow obstruction after bronchodilator use supports the diagnosis.",
      "source": "CDC",
      "url": "https://www.cdc.gov/asthma/diagnosis.html"
    },
    "treatment": {
      "content": "Management involves long-term control of airway inflammation using inhaled corticosteroids and relief of acute symptoms with bronchodilators. Trigger avoidance and regular monitoring are essential components of treatment.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/asthma/treatment/"
    },
    "complications": {
      "content": "Uncontrolled asthma can lead to frequent exacerbations, reduced lung function, and severe asthma attacks requiring emergency care. Chronic inflammation may result in airway remodeling.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/asthma/symptoms-causes"
    },
    "prevention": {
      "content": "Asthma prevention focuses on minimizing exposure to known triggers, adherence to controller medications, and early intervention during symptom worsening. Education and action plans reduce severe attacks.",
      "source": "CDC",
      "url": "https://www.cdc.gov/asthma/prevention.html"
    }
  },

  "Heart Attack (Myocardial Infarction)": {
    "definition": {
      "content": "A heart attack occurs when blood flow to part of the heart muscle is abruptly blocked, causing myocardial ischemia and tissue damage. It is most commonly due to occlusion of a coronary artery.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/heartattack.html"
    },
    "causes": {
      "content": "The primary cause is coronary artery disease resulting from atherosclerotic plaque rupture and thrombosis. Risk factors include hypertension, diabetes, smoking, hyperlipidemia, and sedentary lifestyle.",
      "source": "CDC",
      "url": "https://www.cdc.gov/heartdisease/heart_attack.htm"
    },
    "symptoms": {
      "content": "Symptoms include chest pain or pressure, pain radiating to the arm or jaw, shortness of breath, nausea, and sweating. Presentation may be atypical in women and older adults.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/heart-attack/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on clinical presentation, electrocardiogram changes, and elevated cardiac biomarkers such as troponins. Imaging may be used to assess cardiac damage.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/heart-disease-tests.html"
    },
    "treatment": {
      "content": "Treatment includes rapid restoration of blood flow using antiplatelet therapy, thrombolysis, or percutaneous coronary intervention. Long-term management involves lifestyle modification and medications.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/heart-attack/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include heart failure, arrhythmias, cardiogenic shock, and sudden cardiac death. Early treatment significantly reduces complication risk.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/heartattack.html"
    },
    "prevention": {
      "content": "Prevention focuses on controlling cardiovascular risk factors such as blood pressure, cholesterol, diabetes, and smoking cessation. Regular exercise and a heart-healthy diet are essential.",
      "source": "CDC",
      "url": "https://www.cdc.gov/heartdisease/prevention.htm"
    }
  },

  "Type 2 Diabetes Mellitus": {
    "definition": {
      "content": "Type 2 diabetes mellitus is a metabolic disorder characterized by insulin resistance and relative insulin deficiency, resulting in chronic hyperglycemia. It is the most common form of diabetes.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diabetestype2.html"
    },
    "causes": {
      "content": "The disease develops due to a combination of genetic predisposition and lifestyle factors such as obesity, physical inactivity, and poor diet. Insulin resistance plays a central role in its pathogenesis.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/type-2-diabetes/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include increased thirst, frequent urination, fatigue, blurred vision, and slow wound healing. Many patients remain asymptomatic in early stages.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/type-2-diabetes/"
    },
    "diagnosis": {
      "content": "Diagnosis is made using blood glucose measurements such as fasting plasma glucose, HbA1c levels, or oral glucose tolerance testing. Persistent hyperglycemia confirms the diagnosis.",
      "source": "CDC",
      "url": "https://www.cdc.gov/diabetes/basics/diagnosis.html"
    },
    "treatment": {
      "content": "Treatment involves lifestyle modification including diet and exercise, along with oral hypoglycemic agents or insulin therapy when required. Glycemic control reduces long-term complications.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diabetestreatment.html"
    },
    "complications": {
      "content": "Chronic diabetes can lead to complications such as cardiovascular disease, nephropathy, neuropathy, retinopathy, and increased infection risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/type-2-diabetes/symptoms-causes"
    },
    "prevention": {
      "content": "Type 2 diabetes can often be prevented through weight management, regular physical activity, and a balanced diet. Early intervention in high-risk individuals is effective.",
      "source": "CDC",
      "url": "https://www.cdc.gov/diabetes/prevention/index.html"
    }
  },
  
  "Pneumonia": {
    "definition": {
      "content": "Pneumonia is an acute infection of the lung parenchyma that causes inflammation of the alveoli, which may fill with fluid or pus. It can affect one or both lungs and impair gas exchange.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/pneumonia.html"
    },
    "causes": {
      "content": "Pneumonia is commonly caused by bacterial, viral, or fungal pathogens, with Streptococcus pneumoniae being a frequent bacterial cause. Aspiration and weakened immune defenses increase susceptibility.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/pneumonia/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include cough with sputum, fever, chills, shortness of breath, and chest pain that worsens with breathing. Older adults may present with confusion rather than respiratory symptoms.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/pneumonia/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on clinical evaluation, chest imaging such as X-ray, and laboratory tests to identify the causative organism. Oxygen saturation assessment helps determine severity.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/chest-xray.html"
    },
    "treatment": {
      "content": "Treatment depends on the cause and severity and may include antibiotics, antivirals, supportive oxygen therapy, and hydration. Severe cases may require hospitalization.",
      "source": "CDC",
      "url": "https://www.cdc.gov/pneumonia/treatment.html"
    },
    "complications": {
      "content": "Complications include respiratory failure, pleural effusion, sepsis, and lung abscess formation. Risk is higher in elderly patients and those with chronic illnesses.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/pneumonia/symptoms-causes"
    },
    "prevention": {
      "content": "Prevention includes vaccination, proper hand hygiene, smoking cessation, and management of underlying health conditions. Vaccines significantly reduce severe disease risk.",
      "source": "CDC",
      "url": "https://www.cdc.gov/pneumonia/prevention.html"
    }
  },

  "Stroke (Cerebrovascular Accident)": {
    "definition": {
      "content": "A stroke occurs when blood supply to part of the brain is interrupted or reduced, leading to neuronal injury. It may be ischemic due to vessel occlusion or hemorrhagic due to vessel rupture.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/stroke.html"
    },
    "causes": {
      "content": "Ischemic stroke is caused by thrombosis or embolism, while hemorrhagic stroke results from weakened or ruptured blood vessels. Hypertension, atrial fibrillation, and atherosclerosis are major risk factors.",
      "source": "CDC",
      "url": "https://www.cdc.gov/stroke/causes.htm"
    },
    "symptoms": {
      "content": "Symptoms include sudden weakness on one side of the body, facial droop, speech difficulty, vision loss, and severe headache. Rapid symptom recognition is critical for outcome.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/stroke/symptoms/"
    },
    "diagnosis": {
      "content": "Diagnosis requires urgent neuroimaging such as CT or MRI to differentiate ischemic from hemorrhagic stroke. Clinical scoring systems assist in severity assessment.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/ct-scan.html"
    },
    "treatment": {
      "content": "Treatment depends on stroke type and includes thrombolytic therapy, mechanical thrombectomy, or surgical intervention. Early reperfusion therapy improves neurological recovery.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/stroke/diagnosis-treatment"
    },
    "complications": {
      "content": "Stroke may result in long-term disability such as paralysis, speech impairment, cognitive deficits, and emotional changes. Rehabilitation is essential for functional recovery.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/stroke.html"
    },
    "prevention": {
      "content": "Prevention focuses on controlling blood pressure, diabetes, and cholesterol, along with smoking cessation and physical activity. Anticoagulation may be required in high-risk individuals.",
      "source": "CDC",
      "url": "https://www.cdc.gov/stroke/prevention.htm"
    }
  },

  "Hypertension (High Blood Pressure)": {
    "definition": {
      "content": "Hypertension is a chronic condition characterized by persistently elevated arterial blood pressure. It increases the workload on the heart and damages blood vessels over time.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/highbloodpressure.html"
    },
    "causes": {
      "content": "Primary hypertension develops due to genetic and lifestyle factors such as high sodium intake, obesity, and physical inactivity. Secondary hypertension results from identifiable medical conditions.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/high-blood-pressure/symptoms-causes"
    },
    "symptoms": {
      "content": "Hypertension is often asymptomatic and known as a silent condition. Severe hypertension may cause headaches, dizziness, or visual disturbances.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/high-blood-pressure-hypertension/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on repeated blood pressure measurements using standardized techniques. Ambulatory monitoring may be used to confirm persistent elevation.",
      "source": "CDC",
      "url": "https://www.cdc.gov/bloodpressure/measure.htm"
    },
    "treatment": {
      "content": "Treatment includes lifestyle modification and antihypertensive medications such as ACE inhibitors, calcium channel blockers, or diuretics. Long-term control reduces cardiovascular risk.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/highbloodpressuretreatment.html"
    },
    "complications": {
      "content": "Uncontrolled hypertension can lead to heart disease, stroke, kidney failure, and vision loss. Organ damage develops gradually over time.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/high-blood-pressure/symptoms-causes"
    },
    "prevention": {
      "content": "Prevention involves maintaining a healthy diet, reducing salt intake, regular exercise, and stress management. Early screening enables timely intervention.",
      "source": "CDC",
      "url": "https://www.cdc.gov/bloodpressure/prevent.htm"
    }
  },
  
  "Chronic Obstructive Pulmonary Disease (COPD)": {
    "definition": {
      "content": "Chronic obstructive pulmonary disease is a progressive lung disorder characterized by persistent airflow limitation due to chronic bronchitis, emphysema, or both. It results in impaired gas exchange and increasing respiratory difficulty.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/copd.html"
    },
    "causes": {
      "content": "COPD is primarily caused by long-term exposure to irritating gases or particulate matter, most commonly cigarette smoke. Occupational dust, air pollution, and genetic factors such as alpha-1 antitrypsin deficiency also contribute.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/copd/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include chronic cough, sputum production, shortness of breath, and wheezing. Symptoms typically worsen over time and are exacerbated by respiratory infections.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/chronic-obstructive-pulmonary-disease-copd/"
    },
    "diagnosis": {
      "content": "Diagnosis is confirmed using spirometry, which demonstrates persistent airflow obstruction that is not fully reversible. Clinical history and imaging may support disease assessment.",
      "source": "CDC",
      "url": "https://www.cdc.gov/copd/diagnosis.html"
    },
    "treatment": {
      "content": "Treatment focuses on symptom control and slowing disease progression through bronchodilators, inhaled corticosteroids, pulmonary rehabilitation, and smoking cessation. Oxygen therapy may be required in advanced disease.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/copdtreatment.html"
    },
    "complications": {
      "content": "Complications include recurrent respiratory infections, respiratory failure, pulmonary hypertension, and reduced quality of life. Acute exacerbations contribute to disease progression.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/copd/symptoms-causes"
    },
    "prevention": {
      "content": "Prevention primarily involves avoiding tobacco smoke and reducing exposure to lung irritants. Early detection and smoking cessation significantly reduce disease progression.",
      "source": "CDC",
      "url": "https://www.cdc.gov/copd/prevention.html"
    }
  },

  "Gastroesophageal Reflux Disease (GERD)": {
    "definition": {
      "content": "Gastroesophageal reflux disease is a chronic condition in which stomach acid repeatedly flows back into the esophagus, causing mucosal irritation. Persistent reflux leads to esophageal inflammation and symptoms.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/gerd.html"
    },
    "causes": {
      "content": "GERD results from dysfunction of the lower esophageal sphincter, allowing gastric contents to reflux into the esophagus. Obesity, pregnancy, hiatal hernia, and dietary factors increase risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/gerd/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include heartburn, regurgitation, chest discomfort, and difficulty swallowing. Chronic cough or hoarseness may occur due to acid irritation.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/heartburn-and-acid-reflux/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on clinical history and response to acid-suppressing therapy. Endoscopy and pH monitoring are used in persistent or complicated cases.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/endoscopy.html"
    },
    "treatment": {
      "content": "Treatment includes lifestyle modifications, proton pump inhibitors, and H2 receptor blockers to reduce acid production. Surgical intervention may be considered for refractory disease.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/gerd/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include esophagitis, esophageal strictures, Barrett’s esophagus, and increased risk of esophageal adenocarcinoma. Early treatment reduces long-term risk.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/gerd.html"
    },
    "prevention": {
      "content": "Prevention strategies include weight management, avoiding trigger foods, elevating the head during sleep, and avoiding late meals. Lifestyle modification is central to symptom control.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/heartburn-and-acid-reflux/"
    }
  },

  "Urinary Tract Infection (UTI)": {
    "definition": {
      "content": "A urinary tract infection is an infection involving any part of the urinary system, most commonly the bladder and urethra. It is usually caused by bacterial invasion of the urinary tract.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/urinarytractinfections.html"
    },
    "causes": {
      "content": "UTIs are most commonly caused by Escherichia coli entering the urinary tract. Risk factors include poor hygiene, urinary retention, catheter use, and anatomical abnormalities.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/urinary-tract-infection/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include dysuria, frequent urination, urgency, cloudy urine, and lower abdominal pain. Fever and flank pain suggest upper urinary tract involvement.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/urinary-tract-infections-utis/"
    },
    "diagnosis": {
      "content": "Diagnosis is confirmed through urine analysis and culture to identify the causative organism. Imaging is reserved for recurrent or complicated infections.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/urinalysis/"
    },
    "treatment": {
      "content": "Treatment involves appropriate antibiotic therapy based on organism sensitivity. Adequate hydration and symptom relief measures support recovery.",
      "source": "CDC",
      "url": "https://www.cdc.gov/antibiotic-use/uti.html"
    },
    "complications": {
      "content": "Untreated UTIs can lead to pyelonephritis, sepsis, and kidney damage. Recurrent infections may indicate underlying structural abnormalities.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/urinary-tract-infection/symptoms-causes"
    },
    "prevention": {
      "content": "Preventive measures include proper hydration, good hygiene practices, and timely treatment of urinary symptoms. In recurrent cases, prophylactic strategies may be used.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/urinary-tract-infections-utis/"
    }
  },
  
  "Migraine": {
    "definition": {
      "content": "Migraine is a primary neurological disorder characterized by recurrent episodes of moderate to severe headache, often associated with sensory disturbances. It involves abnormal neuronal excitability and altered pain processing in the brain.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/migraine.html"
    },
    "causes": {
      "content": "Migraine is caused by a combination of genetic susceptibility and neurovascular dysregulation. Triggers include hormonal changes, stress, certain foods, sleep disturbances, and sensory stimuli.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/migraine-headache/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include throbbing headache, nausea, vomiting, photophobia, and phonophobia. Some patients experience aura with visual or sensory disturbances preceding the headache.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/migraine/"
    },
    "diagnosis": {
      "content": "Diagnosis is primarily clinical, based on headache history and symptom patterns. Neuroimaging is reserved for atypical presentations or neurological deficits.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/migraine.html"
    },
    "treatment": {
      "content": "Treatment includes acute pain relief with NSAIDs or triptans and preventive therapy using beta-blockers, anticonvulsants, or CGRP inhibitors. Trigger avoidance is an essential part of management.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/migraine-headache/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include medication-overuse headache and significant impairment in daily functioning. Chronic migraine can lead to reduced quality of life.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/migraine/"
    },
    "prevention": {
      "content": "Prevention focuses on identifying and avoiding triggers, maintaining regular sleep patterns, and using preventive medications in frequent attacks.",
      "source": "CDC",
      "url": "https://www.cdc.gov/migraine/index.htm"
    }
  },

  "Osteoarthritis": {
    "definition": {
      "content": "Osteoarthritis is a degenerative joint disease characterized by progressive cartilage breakdown and joint remodeling. It leads to pain, stiffness, and reduced joint mobility.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/osteoarthritis.html"
    },
    "causes": {
      "content": "Osteoarthritis results from mechanical wear and tear combined with aging-related changes in joint tissues. Obesity, joint injury, and genetic factors increase risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/osteoarthritis/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include joint pain, stiffness after inactivity, reduced range of motion, and crepitus. Symptoms worsen with activity and improve with rest.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/osteoarthritis/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on clinical assessment and imaging such as X-rays showing joint space narrowing and osteophyte formation. Laboratory tests help exclude inflammatory arthritis.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/x-rays.html"
    },
    "treatment": {
      "content": "Treatment focuses on pain control and functional improvement through exercise, weight management, analgesics, and physical therapy. Joint replacement may be required in advanced disease.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/osteoarthritis/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include chronic pain, disability, and reduced independence. Progressive joint damage may necessitate surgical intervention.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/osteoarthritis/"
    },
    "prevention": {
      "content": "Prevention includes maintaining a healthy weight, regular low-impact exercise, and preventing joint injuries. Early management slows disease progression.",
      "source": "CDC",
      "url": "https://www.cdc.gov/arthritis/prevention.htm"
    }
  },

  "Parkinson’s Disease": {
    "definition": {
      "content": "Parkinson’s disease is a progressive neurodegenerative disorder characterized by loss of dopaminergic neurons in the substantia nigra. It leads to motor and non-motor dysfunction.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/parkinsonsdisease.html"
    },
    "causes": {
      "content": "The disease results from a combination of genetic and environmental factors leading to neuronal degeneration. Oxidative stress and abnormal protein aggregation contribute to pathogenesis.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/parkinsons-disease/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include resting tremor, bradykinesia, rigidity, and postural instability. Non-motor symptoms such as depression and sleep disturbances are common.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/parkinsons-disease/symptoms/"
    },
    "diagnosis": {
      "content": "Diagnosis is clinical and based on characteristic motor features and response to dopaminergic therapy. Neuroimaging may support diagnosis in uncertain cases.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/parkinsonsdisease.html"
    },
    "treatment": {
      "content": "Treatment focuses on symptom management using dopaminergic medications such as levodopa. Advanced cases may benefit from deep brain stimulation.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/parkinsons-disease/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include motor fluctuations, cognitive decline, falls, and autonomic dysfunction. Disease progression leads to increasing disability.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/parkinsons-disease/"
    },
    "prevention": {
      "content": "There is no proven prevention, but regular physical activity and early treatment may slow functional decline. Ongoing research explores neuroprotective strategies.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/parkinsonsdisease.html"
    }
  },

  "Depression (Major Depressive Disorder)": {
    "definition": {
      "content": "Major depressive disorder is a mood disorder characterized by persistent low mood, loss of interest or pleasure, and impaired daily functioning. It involves dysregulation of neurotransmitters and stress-related neural pathways.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/depression.html"
    },
    "causes": {
      "content": "Depression results from a combination of genetic vulnerability, neurochemical imbalance, psychological stress, and environmental factors. Chronic stress and traumatic life events significantly increase risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/depression/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include persistent sadness, fatigue, sleep disturbances, changes in appetite, difficulty concentrating, and feelings of worthlessness. Symptoms must persist for at least two weeks for diagnosis.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/clinical-depression/"
    },
    "diagnosis": {
      "content": "Diagnosis is clinical and based on standardized diagnostic criteria and symptom assessment. Screening tools and psychiatric evaluation help confirm severity and rule out medical causes.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/depression.html"
    },
    "treatment": {
      "content": "Treatment includes psychotherapy, antidepressant medications, or a combination of both. Treatment choice depends on symptom severity and patient response.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/depression/diagnosis-treatment"
    },
    "complications": {
      "content": "Untreated depression can lead to substance abuse, impaired social functioning, and increased risk of suicide. Chronic depression affects physical health and quality of life.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/clinical-depression/"
    },
    "prevention": {
      "content": "Prevention strategies include stress management, early mental health support, and maintaining social connections. Prompt treatment of early symptoms reduces recurrence.",
      "source": "CDC",
      "url": "https://www.cdc.gov/mentalhealth/depression/index.htm"
    }
  },

  "Anxiety Disorder (Generalized Anxiety Disorder)": {
    "definition": {
      "content": "Generalized anxiety disorder is characterized by excessive and persistent worry that is difficult to control and interferes with daily activities. It involves heightened autonomic nervous system activity.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/anxiety.html"
    },
    "causes": {
      "content": "The disorder arises from genetic predisposition, altered brain chemistry, and environmental stressors. Chronic stress and traumatic experiences contribute significantly.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/generalized-anxiety-disorder/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include restlessness, irritability, muscle tension, difficulty concentrating, and sleep disturbances. Physical symptoms often accompany psychological distress.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/generalised-anxiety-disorder/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on clinical evaluation and symptom duration exceeding six months. Screening questionnaires support diagnostic assessment.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/anxiety.html"
    },
    "treatment": {
      "content": "Treatment includes cognitive behavioral therapy and pharmacologic agents such as selective serotonin reuptake inhibitors. Lifestyle modifications support symptom control.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/generalized-anxiety-disorder/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include impaired occupational performance, depression, and substance misuse. Untreated anxiety increases cardiovascular and gastrointestinal symptoms.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/generalised-anxiety-disorder/"
    },
    "prevention": {
      "content": "Preventive measures focus on stress reduction, early mental health intervention, and maintaining healthy coping mechanisms. Social support plays a protective role.",
      "source": "CDC",
      "url": "https://www.cdc.gov/mentalhealth/anxiety/index.htm"
    }
  },

  "Anemia": {
    "definition": {
      "content": "Anemia is a condition characterized by reduced oxygen-carrying capacity of the blood due to decreased hemoglobin or red blood cell count. It results in impaired tissue oxygenation.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/anemia.html"
    },
    "causes": {
      "content": "Anemia may result from nutritional deficiencies, blood loss, bone marrow disorders, or increased red cell destruction. Iron deficiency is the most common cause worldwide.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/anemia/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include fatigue, weakness, pallor, shortness of breath, and dizziness. Severity depends on the degree and rate of hemoglobin decline.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/anaemia/"
    },
    "diagnosis": {
      "content": "Diagnosis is confirmed through complete blood count and additional tests to determine the underlying cause. Hemoglobin levels guide severity classification.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/"
    },
    "treatment": {
      "content": "Treatment depends on etiology and may include iron supplementation, vitamin replacement, blood transfusion, or treatment of underlying disease.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/anemia/diagnosis-treatment"
    },
    "complications": {
      "content": "Severe or chronic anemia can lead to heart strain, reduced exercise tolerance, and pregnancy-related complications. Untreated anemia worsens comorbid conditions.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/anaemia/"
    },
    "prevention": {
      "content": "Prevention involves adequate nutritional intake, treatment of chronic conditions, and screening in high-risk populations. Early detection prevents complications.",
      "source": "CDC",
      "url": "https://www.cdc.gov/nutrition/micronutrient-malnutrition/iron-deficiency-anemia.html"
    }
  },

  "Glaucoma": {
    "definition": {
      "content": "Glaucoma is a group of optic neuropathies characterized by progressive damage to the optic nerve, often associated with elevated intraocular pressure. It can lead to irreversible vision loss if untreated.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/glaucoma.html"
    },
    "causes": {
      "content": "Glaucoma is caused by impaired drainage of aqueous humor, leading to increased intraocular pressure. Genetic predisposition, aging, and certain medical conditions increase risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/glaucoma/symptoms-causes"
    },
    "symptoms": {
      "content": "Early-stage glaucoma is often asymptomatic. As the disease progresses, patients may experience peripheral vision loss, eye pain, blurred vision, or halos around lights.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/glaucoma/"
    },
    "diagnosis": {
      "content": "Diagnosis involves measurement of intraocular pressure, optic nerve examination, visual field testing, and retinal imaging. Early detection is critical to prevent vision loss.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/glaucoma.html"
    },
    "treatment": {
      "content": "Treatment aims to lower intraocular pressure using medicated eye drops, laser therapy, or surgery. Early treatment slows disease progression but does not reverse damage.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/glaucoma/diagnosis-treatment"
    },
    "complications": {
      "content": "Untreated glaucoma can result in permanent vision loss and blindness. Visual impairment significantly affects quality of life and independence.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/glaucoma/"
    },
    "prevention": {
      "content": "Regular eye examinations and early detection are key preventive measures. Adherence to prescribed therapy reduces risk of progression.",
      "source": "CDC",
      "url": "https://www.cdc.gov/visionhealth/resources/features/glaucoma-awareness.html"
    }
  },

  "Hearing Loss": {
    "definition": {
      "content": "Hearing loss is a partial or complete inability to hear sounds and may affect one or both ears. It can result from damage to the auditory system at various levels.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/hearingloss.html"
    },
    "causes": {
      "content": "Causes include aging-related degeneration, prolonged noise exposure, infections, ototoxic medications, and congenital abnormalities. Sensorineural hearing loss is the most common type.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/hearing-loss/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include difficulty understanding speech, muffled sounds, and increased volume requirements. Tinnitus may accompany hearing loss.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/hearing-loss/"
    },
    "diagnosis": {
      "content": "Diagnosis is made through audiometric testing to assess hearing thresholds and speech recognition. Additional tests may identify underlying causes.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/hearingtests.html"
    },
    "treatment": {
      "content": "Treatment depends on cause and severity and may include hearing aids, cochlear implants, or medical management of underlying conditions. Early intervention improves outcomes.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/hearing-loss/diagnosis-treatment"
    },
    "complications": {
      "content": "Untreated hearing loss can lead to social isolation, cognitive decline, and reduced quality of life. Communication difficulties affect mental health.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/hearing-loss/"
    },
    "prevention": {
      "content": "Prevention includes avoiding excessive noise exposure, using hearing protection, and early screening. Prompt treatment of ear infections reduces long-term damage.",
      "source": "CDC",
      "url": "https://www.cdc.gov/nceh/hearing_loss/default.html"
    }
  },

  "Sarcoidosis": {
    "definition": {
      "content": "Sarcoidosis is a systemic inflammatory disease characterized by the formation of noncaseating granulomas in affected organs. The lungs and lymph nodes are most commonly involved.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/sarcoidosis.html"
    },
    "causes": {
      "content": "The exact cause is unknown, but sarcoidosis is believed to result from an exaggerated immune response to environmental or infectious triggers in genetically susceptible individuals.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/sarcoidosis/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms vary depending on organ involvement and may include cough, shortness of breath, fatigue, weight loss, and skin lesions. Some patients are asymptomatic.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/sarcoidosis/"
    },
    "diagnosis": {
      "content": "Diagnosis involves clinical evaluation, imaging such as chest X-ray, and tissue biopsy demonstrating granulomas. Other causes of granulomatous disease must be excluded.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/sarcoidosis.html"
    },
    "treatment": {
      "content": "Treatment depends on disease severity and may include corticosteroids or immunosuppressive agents. Many cases resolve spontaneously without treatment.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/sarcoidosis/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include pulmonary fibrosis, cardiac involvement, vision problems, and chronic organ damage. Severe disease may be life-threatening.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/sarcoidosis/"
    },
    "prevention": {
      "content": "There is no known prevention for sarcoidosis. Early diagnosis and monitoring help reduce complications and organ damage.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/sarcoidosis.html"
    }
  },
  
  "Chronic Diarrhea": {
    "definition": {
      "content": "Chronic diarrhea is defined as the passage of loose or watery stools lasting longer than four weeks. It reflects an underlying disorder affecting intestinal absorption, secretion, or motility.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diarrhea.html"
    },
    "causes": {
      "content": "Causes include chronic infections, inflammatory bowel disease, malabsorption syndromes, irritable bowel syndrome, and medication side effects. Endocrine and systemic diseases may also contribute.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/symptoms/diarrhea/basics/causes/sym-20050625"
    },
    "symptoms": {
      "content": "Symptoms include persistent loose stools, abdominal pain, bloating, weight loss, and fatigue. Dehydration and electrolyte imbalance may develop in severe cases.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/diarrhoea/"
    },
    "diagnosis": {
      "content": "Diagnosis involves stool studies, blood tests, and evaluation for malabsorption or inflammatory conditions. Endoscopic examination may be required in selected cases.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/stool-tests.html"
    },
    "treatment": {
      "content": "Treatment targets the underlying cause and may include dietary modification, antimicrobials, anti-inflammatory agents, or antidiarrheal medications. Fluid and electrolyte replacement is essential.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/symptoms/diarrhea/diagnosis-treatment/drc-20352246"
    },
    "complications": {
      "content": "Complications include dehydration, malnutrition, electrolyte imbalance, and impaired quality of life. Long-standing diarrhea may indicate serious underlying disease.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/diarrhoea/"
    },
    "prevention": {
      "content": "Prevention depends on cause and includes safe food practices, proper hygiene, and management of chronic gastrointestinal disorders. Early evaluation reduces complications.",
      "source": "CDC",
      "url": "https://www.cdc.gov/healthywater/hygiene/disease/diarrhea.html"
    }
  },

  "Typhoid Fever": {
    "definition": {
      "content": "Typhoid fever is a systemic bacterial infection caused by Salmonella enterica serotype Typhi. It is transmitted through contaminated food or water and can cause severe illness.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/typhoidfever.html"
    },
    "causes": {
      "content": "The disease is caused by ingestion of food or water contaminated with Salmonella Typhi. Poor sanitation and inadequate hygiene facilitate transmission.",
      "source": "CDC",
      "url": "https://www.cdc.gov/typhoid-fever/causes.html"
    },
    "symptoms": {
      "content": "Symptoms include prolonged fever, abdominal pain, headache, diarrhea or constipation, and weakness. Severe cases may develop intestinal bleeding or perforation.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/typhoid-fever/"
    },
    "diagnosis": {
      "content": "Diagnosis is confirmed by blood culture identifying Salmonella Typhi. Stool or bone marrow cultures may aid diagnosis in later stages.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/blood-culture/"
    },
    "treatment": {
      "content": "Treatment involves appropriate antibiotic therapy and supportive care including hydration. Early treatment significantly reduces mortality and complications.",
      "source": "CDC",
      "url": "https://www.cdc.gov/typhoid-fever/treatment.html"
    },
    "complications": {
      "content": "Complications include intestinal perforation, hemorrhage, sepsis, and neurological manifestations. Delayed treatment increases risk of death.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/typhoid-fever/"
    },
    "prevention": {
      "content": "Prevention includes vaccination, safe food and water practices, and proper sanitation. Travelers to endemic regions should take preventive measures.",
      "source": "CDC",
      "url": "https://www.cdc.gov/typhoid-fever/prevention.html"
    }
  },

  "Q Fever": {
    "definition": {
      "content": "Q fever is a zoonotic infection caused by Coxiella burnetii, primarily transmitted from livestock to humans. It can present as acute or chronic disease.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/qfever.html"
    },
    "causes": {
      "content": "Infection occurs through inhalation of contaminated aerosols from infected animals such as cattle, sheep, and goats. Occupational exposure is a major risk factor.",
      "source": "CDC",
      "url": "https://www.cdc.gov/qfever/causes.html"
    },
    "symptoms": {
      "content": "Acute Q fever presents with fever, headache, fatigue, muscle pain, and pneumonia or hepatitis. Chronic infection may involve endocarditis.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/q-fever/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on serologic testing to detect antibodies against Coxiella burnetii. PCR testing may assist in early detection.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/antibody-tests/"
    },
    "treatment": {
      "content": "Treatment involves antibiotic therapy, most commonly doxycycline. Chronic Q fever requires prolonged treatment and careful monitoring.",
      "source": "CDC",
      "url": "https://www.cdc.gov/qfever/treatment.html"
    },
    "complications": {
      "content": "Chronic Q fever can lead to endocarditis, vascular infections, and long-term fatigue. Immunocompromised individuals are at higher risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/q-fever/symptoms-causes"
    },
    "prevention": {
      "content": "Prevention includes avoiding exposure to infected animals and proper handling of animal products. Occupational safety measures reduce transmission risk.",
      "source": "CDC",
      "url": "https://www.cdc.gov/qfever/prevention.html"
    }
  },
  
  "Chronic Diarrhea": {
    "definition": {
      "content": "Chronic diarrhea is defined as the passage of loose or watery stools lasting longer than four weeks. It reflects an underlying disorder affecting intestinal absorption, secretion, or motility.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diarrhea.html"
    },
    "causes": {
      "content": "Causes include chronic infections, inflammatory bowel disease, malabsorption syndromes, irritable bowel syndrome, and medication side effects. Endocrine and systemic diseases may also contribute.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/symptoms/diarrhea/basics/causes/sym-20050625"
    },
    "symptoms": {
      "content": "Symptoms include persistent loose stools, abdominal pain, bloating, weight loss, and fatigue. Dehydration and electrolyte imbalance may develop in severe cases.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/diarrhoea/"
    },
    "diagnosis": {
      "content": "Diagnosis involves stool studies, blood tests, and evaluation for malabsorption or inflammatory conditions. Endoscopic examination may be required in selected cases.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/stool-tests.html"
    },
    "treatment": {
      "content": "Treatment targets the underlying cause and may include dietary modification, antimicrobials, anti-inflammatory agents, or antidiarrheal medications. Fluid and electrolyte replacement is essential.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/symptoms/diarrhea/diagnosis-treatment/drc-20352246"
    },
    "complications": {
      "content": "Complications include dehydration, malnutrition, electrolyte imbalance, and impaired quality of life. Long-standing diarrhea may indicate serious underlying disease.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/diarrhoea/"
    },
    "prevention": {
      "content": "Prevention depends on cause and includes safe food practices, proper hygiene, and management of chronic gastrointestinal disorders. Early evaluation reduces complications.",
      "source": "CDC",
      "url": "https://www.cdc.gov/healthywater/hygiene/disease/diarrhea.html"
    }
  },
  "Typhoid Fever": {
    "definition": {
      "content": "Typhoid fever is a systemic bacterial infection caused by Salmonella enterica serotype Typhi. It is transmitted through contaminated food or water and can cause severe illness.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/typhoidfever.html"
    },
    "causes": {
      "content": "The disease is caused by ingestion of food or water contaminated with Salmonella Typhi. Poor sanitation and inadequate hygiene facilitate transmission.",
      "source": "CDC",
      "url": "https://www.cdc.gov/typhoid-fever/causes.html"
    },
    "symptoms": {
      "content": "Symptoms include prolonged fever, abdominal pain, headache, diarrhea or constipation, and weakness. Severe cases may develop intestinal bleeding or perforation.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/typhoid-fever/"
    },
    "diagnosis": {
      "content": "Diagnosis is confirmed by blood culture identifying Salmonella Typhi. Stool or bone marrow cultures may aid diagnosis in later stages.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/blood-culture/"
    },
    "treatment": {
      "content": "Treatment involves appropriate antibiotic therapy and supportive care including hydration. Early treatment significantly reduces mortality and complications.",
      "source": "CDC",
      "url": "https://www.cdc.gov/typhoid-fever/treatment.html"
    },
    "complications": {
      "content": "Complications include intestinal perforation, hemorrhage, sepsis, and neurological manifestations. Delayed treatment increases risk of death.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/typhoid-fever/"
    },
    "prevention": {
      "content": "Prevention includes vaccination, safe food and water practices, and proper sanitation. Travelers to endemic regions should take preventive measures.",
      "source": "CDC",
      "url": "https://www.cdc.gov/typhoid-fever/prevention.html"
    }
  },
  "Q Fever": {
    "definition": {
      "content": "Q fever is a zoonotic infection caused by Coxiella burnetii, primarily transmitted from livestock to humans. It can present as acute or chronic disease.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/qfever.html"
    },
    "causes": {
      "content": "Infection occurs through inhalation of contaminated aerosols from infected animals such as cattle, sheep, and goats. Occupational exposure is a major risk factor.",
      "source": "CDC",
      "url": "https://www.cdc.gov/qfever/causes.html"
    },
    "symptoms": {
      "content": "Acute Q fever presents with fever, headache, fatigue, muscle pain, and pneumonia or hepatitis. Chronic infection may involve endocarditis.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/q-fever/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on serologic testing to detect antibodies against Coxiella burnetii. PCR testing may assist in early detection.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/antibody-tests/"
    },
    "treatment": {
      "content": "Treatment involves antibiotic therapy, most commonly doxycycline. Chronic Q fever requires prolonged treatment and careful monitoring.",
      "source": "CDC",
      "url": "https://www.cdc.gov/qfever/treatment.html"
    },
    "complications": {
      "content": "Chronic Q fever can lead to endocarditis, vascular infections, and long-term fatigue. Immunocompromised individuals are at higher risk.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/q-fever/symptoms-causes"
    },
    "prevention": {
      "content": "Prevention includes avoiding exposure to infected animals and proper handling of animal products. Occupational safety measures reduce transmission risk.",
      "source": "CDC",
      "url": "https://www.cdc.gov/qfever/prevention.html"
    }
  },
  
  "Gastritis": {
    "definition": {
      "content": "Gastritis is an inflammatory condition of the gastric mucosa that may be acute or chronic. It results from disruption of the stomach’s protective lining, leading to mucosal injury.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/gastritis.html"
    },
    "causes": {
      "content": "Common causes include Helicobacter pylori infection, prolonged NSAID use, excessive alcohol consumption, and autoimmune mechanisms. Severe stress and bile reflux may also contribute.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/gastritis/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms include epigastric pain, nausea, vomiting, bloating, and indigestion. Some patients may be asymptomatic, especially in chronic gastritis.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/gastritis/"
    },
    "diagnosis": {
      "content": "Diagnosis is based on clinical history, endoscopy with biopsy, and testing for H. pylori. Blood tests may help identify anemia or autoimmune causes.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/diagnostic-tests/endoscopy/"
    },
    "treatment": {
      "content": "Treatment involves eliminating the underlying cause and using acid-suppressive therapy such as proton pump inhibitors or H2 blockers. Antibiotics are required for H. pylori infection.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/gastritis/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include peptic ulcer disease, gastrointestinal bleeding, and increased risk of gastric cancer in chronic untreated cases.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/gastritis/"
    },
    "prevention": {
      "content": "Prevention includes avoiding excessive NSAID use, limiting alcohol intake, and treating H. pylori infection promptly. Dietary modifications reduce symptom recurrence.",
      "source": "CDC",
      "url": "https://www.cdc.gov/ulcer/index.html"
    }
  },

  "Vasculitis": {
    "definition": {
      "content": "Vasculitis is a group of disorders characterized by inflammation of blood vessel walls, leading to vessel narrowing, occlusion, or rupture. It can affect vessels of any size and multiple organs.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/vasculitis.html"
    },
    "causes": {
      "content": "Vasculitis may be idiopathic or secondary to autoimmune disease, infections, medications, or malignancy. Immune-mediated damage plays a central role.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/vasculitis/symptoms-causes"
    },
    "symptoms": {
      "content": "Symptoms vary depending on organs involved and may include fever, fatigue, weight loss, skin rash, neuropathy, and organ-specific dysfunction.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/vasculitis/"
    },
    "diagnosis": {
      "content": "Diagnosis involves blood tests for inflammation and autoantibodies, imaging studies, and tissue biopsy. Accurate classification guides treatment decisions.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/lab-tests/erythrocyte-sedimentation-rate-esr/"
    },
    "treatment": {
      "content": "Treatment typically involves corticosteroids and immunosuppressive agents. Therapy is tailored based on disease severity and organ involvement.",
      "source": "Mayo Clinic",
      "url": "https://www.mayoclinic.org/diseases-conditions/vasculitis/diagnosis-treatment"
    },
    "complications": {
      "content": "Complications include organ damage, thrombosis, aneurysm formation, and relapse. Delayed treatment increases morbidity.",
      "source": "NHS",
      "url": "https://www.nhs.uk/conditions/vasculitis/"
    },
    "prevention": {
      "content": "There is no specific prevention, but early diagnosis and appropriate immunosuppression reduce long-term damage. Regular monitoring is essential.",
      "source": "MedlinePlus",
      "url": "https://medlineplus.gov/vasculitis.html"
    }
  }


}






# ------------------------------------------------------------------
# Build rows
# ------------------------------------------------------------------

rows = []

for disease, concepts in KB.items():
    for concept, payload in concepts.items():
        rows.append({
            "disease": disease,
            "concept": concept,
            "content": payload["content"],
            "source_name": payload["source"],
            "source_url": payload["url"]
        })

df = pd.DataFrame(rows)

# ------------------------------------------------------------------
# Save CSV
# ------------------------------------------------------------------

df.to_csv(OUTPUT_FILE, index=False)

print("✅ Dataset created")
print("Rows:", len(df))
print("Diseases:", df["disease"].nunique())
print("Saved as:", OUTPUT_FILE)
