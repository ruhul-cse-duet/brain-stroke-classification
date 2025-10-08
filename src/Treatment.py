import streamlit as st

def treatment(output):
    if output == 'Normal':
        st.markdown("""
        ### ✅ Normal
        No acute stroke detected by the classifier. If symptoms persist or clinical suspicion remains, follow local stroke protocol and consider further imaging (MRI DWI/FLAIR, MRA/CTA).
        """)


    elif output == 'Bleeding':
        st.markdown("""
        ### 🩸 Intracranial Hemorrhage (Bleeding) – Initial Guidance
        - Activate stroke/ICH pathway; consult neurology/neurosurgery urgently.
        - Control blood pressure per local protocol (e.g., target SBP <140–160 if safe).
        - Reverse anticoagulation if applicable (vitamin K, PCC, idarucizumab/andexanet per agent).
        - Manage ICP: head elevation 30°, consider hyperosmolar therapy as indicated.
        - Avoid antiplatelet/anticoagulants until cleared.
        - Repeat imaging if clinical status changes.
        """)


    elif output == 'Ischemia':
        st.markdown("""
        ### 🧠 Acute Ischemic Stroke – Initial Guidance
        - Activate stroke code; determine time last known well.
        - Thrombolysis eligibility: assess contraindications; consider IV alteplase/tenecteplase within guideline windows.
        - Large vessel occlusion: consider mechanical thrombectomy per imaging and time criteria.
        - Target BP per protocol; manage glucose, temperature, oxygenation.
        - Start antiplatelet after hemorrhage excluded and per post-lysis rules.
        - Secondary prevention planning (etiology workup: AFib, carotids, etc.).
        """)

     