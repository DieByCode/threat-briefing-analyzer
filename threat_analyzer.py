import streamlit as st
import spacy
import json
from datetime import datetime

if not hasattr(st, "already_set_config"):
    st.set_page_config(page_title="Threat Briefing Analyzer", layout="centered")
    st.already_set_config = True

@st.cache_resource
def load_nlp():
    return spacy.load("en_core_web_sm")

nlp = load_nlp()

st.title("Threat Briefing Analyzer")
st.markdown("**Paste any security advisory / CVE → instant summary + checklist**")

text = st.text_area("Threat Briefing Text:", height=320,
    placeholder="Example: Microsoft Teams allows guest users to remove organization members...")

if st.button("Analyze Threat", type="primary", use_container_width=True):
    if not text.strip():
        st.error("Please paste some text.")
    else:
        with st.spinner("Analyzing..."):
            doc = nlp(text)
            products = {e.text for e in doc.ents if e.label_ in ["ORG","PRODUCT","SOFTWARE","GPE"]}
            actions = set()
            keywords = set()

            for token in doc:
                l = token.lemma_.lower()
                if l in {"remove","delete","disable","revoke","block","restrict","exploit","patch","audit","review"}:
                    actions.add(l)
                if l in {"guest","external","permission","role","policy","vulnerability","sharing","privilege","exposure","access"}:
                    keywords.add(l)

            low = text.lower()
            for p in ["teams","microsoft teams","azure ad","sharepoint","onedrive","exchange","office 365"]:
                if p in low:
                    products.add(p.replace("teams","Teams").title())

            summary = (f"**High-risk finding** in **{', '.join(sorted(products)) or 'platform'}** → "
                      f"{', '.join(sorted(keywords)) or 'settings'} may enable {', '.join(sorted(actions)) or 'unauthorized actions'}."
                      if products or keywords or actions else "No critical indicators detected.")

            st.success("Analysis Complete!")
            st.subheader("Threat Summary")
            st.info(summary)

            c1, c2 = st.columns(2)
            with c1:
                st.subheader("Products")
                for p in sorted(products): st.write("• " + p)
            with c2:
                st.subheader("Keywords / Actions")
                for item in sorted(keywords | actions): st.write("• " + item.capitalize())

            st.subheader("Immediate Action Checklist")
            checks = []
            if any(x in keywords for x in ["guest","external","sharing"]): checks.append("Disable guest/external access")
            if any(x in actions for x in ["remove","delete"]): checks.append("Require approval for user removal")
            if any(x in keywords for x in ["permission","role","privilege"]): checks.append("Enforce least-privilege")
            if any(x in actions for x in ["audit","review"]): checks.append("Enable full audit logging")
            if "vulnerability" in keywords or "patch" in actions: checks.append("Apply patches within 72h")

            for c in checks or ["No urgent actions"]:
                st.checkbox(c)

            result = {"summary":summary,"products":sorted(products),"keywords":sorted(keywords),
                      "actions":sorted(actions),"checklist":checks}

            st.download_button("Download Report (JSON)",
                data=json.dumps(result,indent=2),
                file_name=f"report_{datetime.now():%Y%m%d_%H%M%S}.json",
                mime="application/json")

            st.balloons()