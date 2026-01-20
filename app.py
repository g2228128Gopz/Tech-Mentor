import streamlit as st
from huggingface_hub import InferenceClient
import subprocess
import sys
import pandas as pd

st.set_page_config( page_title="Tech Mentor")
HF_TOKEN = ("")

# Dependeries installation
subprocess.check_call([sys.executable, "-m", "pip", "install", "streamlit", "transformers", "huggingface_hub"])

# Model initialization
try:
    client = InferenceClient("zai-org/GLM-4.7-Flash", token=HF_TOKEN)
except Exception as e:
    st.error(f"Error initializing Hugging Face client: {e}")
    client = None

# Session state initialization
DEFAULTS = {
    "stage": "greeting",
    "role": None,
    "answers": {},                
    "score": 0,                   
    "incorrect_keywords": [],     
    "feedback_text": None
}

for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# Customisation for selectbox text color
st.markdown(
    """
    <style>
    /* Selected value inside the selectbox */
    div[data-baseweb="select"] > div {
        color: white !important;
    }

    /* Dropdown options */
    div[data-baseweb="select"] div[role="option"] {
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Roles and Skills List
roles = [
    "-- Select a role --",
    "Data Scientist",
    "Web Developer",
    "Network Engineer",
    "Cybersecurity Analyst",
    "Business Intelligence Developer",
    "Machine Learning Engineer"
]
role = st.session_state.get("role", "Tech Professional")
st.session_state["role"] = role

skills_overview = {
    "Data Scientist": [
        "Programming: Python (Pandas, Scikit-learn), R, SQL",
        "Math/Stats: Statistics, Probability, Linear Algebra, Calculus",
        "Machine Learning: Algorithms, Deep Learning (TensorFlow/PyTorch)",
        "Tools: Big Data (Hadoop, Spark), Cloud (AWS/Azure/GCP), Data Visualization (Tableau)"
    ],
    "Web Developer": [
        "Front-End: HTML, CSS, JavaScript, Frameworks (React, Angular, Vue)",
        "Back-End: Node.js, Python, Java, Databases (SQL/NoSQL)",
        "DevOps: CI/CD, Cloud Basics"
    ],
    "Network Engineer": [
        "Networking: TCP/IP, DNS, Routing/Switching (Cisco, Juniper)",
        "Security: Firewalls, VPNs, IDS/IPS",
        "Cloud: Network Virtualization"
    ],
    "Cybersecurity Analyst": [
        "Security: Threat Hunting, Incident Response, Risk Mitigation",
        "Tools: SIEM, Pen Testing Tools, Ethical Hacking",
        "Compliance: IT Act, Standards"
    ],
    "Business Intelligence Developer": [
        "Data Viz: Power BI, Tableau, Looker",
        "Databases: SQL, Data Warehousing, ETL/ELT",
        "Analysis: Data Modeling, Reporting"
    ],
    "Machine Learning Engineer": [
        "ML/DL: Advanced algorithms, Neural Networks, TensorFlow, PyTorch",
        "Programming: Python, Big Data frameworks (Spark)",
        "Engineering: MLOps, Deployment, Cloud Platforms"
    ]
}

# Define keyword_to_resource mapping in all stages
keyword_to_resource = {
    "Python": "Python Basics",
    "Pandas": "Pandas Docs",
    "Statistics": "Statistics (Khan Academy)",
    "Machine Learning": "ML Concepts",
    "TensorFlow": "TensorFlow Tutorials",
    "PyTorch": "PyTorch Tutorials",
    "SQL": "SQL W3Schools",
    "Tableau": "Tableau Training",
    "AWS": "AWS Training",
    "Spark": "Spark Docs",
    "JavaScript": "MDN JavaScript",
    "React": "React Docs",
    "Node.js": "Node.js Learn",
    "MongoDB": "MongoDB University",
    "Git": "Git Guide",
    "CI/CD": "CI/CD Guide",
    "DNS": "DNS Basics",
    "TCP/IP": "TCP/IP Model",
    "VPN": "VPN Concepts",
    "IDS": "Intrusion Detection",
    "IPS": "Intrusion Prevention",
    "Phishing": "Phishing Awareness",
    "SIEM": "SIEM Tools",
    "Pen Testing": "Penetration Testing",
    "ISO 27001": "ISO 27001 Standard",
    "Power BI": "Power BI Training",
    "Looker": "Looker Training",
    "ETL": "ETL Concepts",
    "Data Modeling": "Data Modeling",
    "Reporting": "Business Reporting",
    "MLOps": "MLOps Concepts",
    "Neural Networks": "Neural Networks",
    "Deep Learning": "PyTorch Tutorials",
    "Visualization": "Tableau Training",
    "Cloud": "AWS Training",
    "Dimensionality Reduction": "ML Concepts",
    "Big Data": "Spark Docs",
    "HTML": "MDN JavaScript",
    "CSS": "MDN JavaScript",
    "Front-End Framework": "React Docs",
    "Web Security": "MDN JavaScript",
    "Database": "MongoDB University",
    "Version Control": "Git Guide",
    "Backend Development": "Node.js Learn",
    "Routing": "TCP/IP Model",
    "Security": "TCP/IP Model",
    "OSI Model": "TCP/IP Model",
    "DHCP": "TCP/IP Model",
    "Email": "TCP/IP Model",
    "Topology": "TCP/IP Model",
    "Transport": "TCP/IP Model",
    "Cabling": "TCP/IP Model",
    "Threats": "Intrusion Detection",
    "Cryptography": "ISO 27001 Standard",
    "Governance": "ISO 27001 Standard",
    "Vulnerability Assessment": "Penetration Testing",
    "Authentication": "ISO 27001 Standard",
    "Monitoring": "SIEM Tools",
    "Social Engineering": "Phishing Awareness",
    "Compliance": "ISO 27001 Standard",
    "Integrity": "ISO 27001 Standard",
    "Access Control": "ISO 27001 Standard",
}

# Define resources_analysis in all stages
resources_analysis = {
    "Python Basics": "https://www.learnpython.org/",
    "Pandas Docs": "https://pandas.pydata.org/docs/getting_started/index.html",
    "Statistics (Khan Academy)": "https://www.khanacademy.org/math/statistics-probability",
    "ML Concepts": "https://www.coursera.org/learn/machine-learning",
    "TensorFlow Tutorials": "https://www.tensorflow.org/tutorials",
    "PyTorch Tutorials": "https://pytorch.org/tutorials/",
    "SQL W3Schools": "https://www.w3schools.com/sql/",
    "Tableau Training": "https://www.tableau.com/learn/training",
    "AWS Training": "https://aws.amazon.com/training/",
    "Spark Docs": "https://spark.apache.org/docs/latest/",
    "MDN JavaScript": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
    "React Docs": "https://react.dev/learn",
    "Node.js Learn": "https://nodejs.org/en/learn",
    "MongoDB University": "https://learn.mongodb.com/",
    "Git Guide": "https://git-scm.com/doc",
    "CI/CD Guide": "https://www.redhat.com/en/topics/devops/what-is-ci-cd",
    "DNS Basics": "https://www.cloudflare.com/learning/dns/what-is-dns/",
    "TCP/IP Model": "https://www.geeksforgeeks.org/tcp-ip-model/",
    "VPN Concepts": "https://www.cisco.com/c/en/us/products/security/vpn-endpoint-security-clients/what-is-vpn.html",
    "Intrusion Detection": "https://www.imperva.com/learn/application-security/intrusion-detection-system-ids/",
    "Intrusion Prevention": "https://www.imperva.com/learn/application-security/intrusion-prevention-system-ips/",
    "Phishing Awareness": "https://www.cisa.gov/news-events/news/avoid-phishing-attacks",
    "SIEM Tools": "https://www.ibm.com/topics/siem",
    "Penetration Testing": "https://www.offensive-security.com/pwk-oscp/",
    "ISO 27001 Standard": "https://www.iso.org/isoiec-27001-information-security.html",
    "Power BI Training": "https://learn.microsoft.com/en-us/power-bi/",
    "Looker Training": "https://cloud.google.com/looker/docs",
    "ETL Concepts": "https://www.talend.com/resources/what-is-etl/",
    "Data Modeling": "https://www.ibm.com/topics/data-modeling",
    "Business Reporting": "https://www.tableau.com/learn/articles/business-reporting",
    "MLOps Concepts": "https://ml-ops.org/",
    "Neural Networks": "https://www.deeplearning.ai/resources/",
}
# Stage 1: Greeting
if st.session_state["stage"] == "greeting":
    st.write("Good day! 🌝 I'm here to help you assess your technical skills and guide you 💡")
   # Column layout
    col1, col2 = st.columns([2,1])

    with col1:
     st.title("Get Ready for Today's Adventure... ")
    if st.button("Let's Go"):
        st.session_state["stage"] = "select_role"
        st.rerun()
    with col2:
        st.image("C:\\Users\\bgopi\\Desktop\\streamlit\\.streamlit\\Techy.avif", width=150)
# stage 2: Role Selection
if st.session_state["stage"] == "select_role":
    selected_role = st.selectbox("Choose your role 👇", roles, key="role_select")
    if selected_role != "-- Select a role --":
        st.session_state.role = selected_role
        st.write("Skills Overview 📑")
        for skill in skills_overview.get(selected_role, []):
            st.write(f"- {skill}")
        if st.button("Proceed to Questions ➡️"):
            st.session_state["stage"] = "questions"
            st.rerun()
    else:
        st.warning("Please select a role to continue.")

        st.image("C:\\Users\\bgopi\\Desktop\\streamlit\\.streamlit\\Techy 1.avif", width=250)
# Question banks for each role
role_questions = {
    "Data Scientist": [
  {"question": "When reconciling asynchronous observational streams from multiple IoT devices where timestamps are irregular and alignment must preserve label semantics for downstream causal inference, which Python library supplies index aware joins, asof merges, time based resampling, and groupby window primitives to simplify reproducible preprocessing?",
    "options": ["NumPy", "Pandas", "Matplotlib", "TensorFlow"],
    "answer": "Pandas",
    "keyword": "Pandas" },
  {"question": "In a small sample clinical trial comparing mean outcomes between two independent arms with unknown variances and approximate normality, which classical inferential procedure yields a test statistic whose null distribution is Student’s t and supports confidence intervals for the mean difference?",
    "options": ["Chi-square", "t-test", "ANOVA", "Regression"],
    "answer": "t-test",
    "keyword": "Statistics"},
  {"question": "When designing an interpretable decision support system that must produce audit ready conditional rules, handle mixed feature types and missingness natively, and allow post hoc pruning for regulatory review, which recursive partitioning algorithm is most appropriate?",
    "options": ["K-Means", "Decision Tree", "DBSCAN", "Apriori"],
    "answer": "Decision Tree",
    "keyword": "Machine Learning" },
  {"question": "For experimental model development requiring dynamic computation graphs, custom autograd behavior, and step by step Pythonic debugging of per example gradients, which deep learning library with eager execution is preferred by researchers?",
    "options": ["PyTorch", "Scikit-learn", "NumPy", "Matplotlib"],
    "answer": "PyTorch",
    "keyword": "Deep Learning" },
  {"question": "When extracting a projection of selected attributes from several normalized relations to feed an analytical pipeline while preserving column semantics and enabling downstream aggregations, which SQL clause explicitly specifies the columns to be returned?",
    "options": ["SELECT", "INSERT", "UPDATE", "DELETE"],
    "answer": "SELECT",
    "keyword": "SQL"},
  {"question": "You must implement a production ETL that aligns irregular sensor series, imputes missing intervals using causal forward fills, computes rolling window features grouped by entity, and exports time window aggregates for model training; which Python library will you use for index aware resampling and groupby window operations?",
    "options": ["NumPy", "Pandas", "Matplotlib", "TensorFlow"],
    "answer": "Pandas",
    "keyword": "Pandas"},
  {"question": "You are asked to evaluate treatment effect heterogeneity across two small cohorts with unequal variances and to report a robust interval estimate for the mean difference; which test provides valid inference under these assumptions?",
    "options": ["Chi-square", "t-test", "ANOVA", "Regression"],
    "answer": "t-test",
    "keyword": "Statistics"},
  {"question": "You need to produce a rule based scoring model that operations can inspect, calibrate thresholds on, and update without retraining a black box; which model class that yields axis aligned splits and human readable if then rules should you choose?",
    "options": ["K-Means", "Decision Tree", "DBSCAN", "Apriori"],
    "answer": "Decision Tree",
    "keyword": "Machine Learning"},
  { "question": "You must prototype a novel loss function that requires per sample gradient inspection, dynamic control flow, and immediate feedback during iterative debugging; which framework with imperative execution and flexible autograd will let you iterate fastest?",
    "options": ["PyTorch", "Scikit-learn", "NumPy", "Matplotlib"],
    "answer": "PyTorch",
    "keyword": "Deep Learning"},
  {"question": "In a data engineering task you must compose a query that projects user identifiers, transaction amounts, and event timestamps from joined tables for downstream aggregation and serving; which SQL clause controls the explicit list of exported attributes?",
    "options": ["SELECT", "INSERT", "UPDATE", "DELETE"],
    "answer": "SELECT",
    "keyword": "SQL"}
],
    "Machine Learning Engineer": [
  {"question": "When constructing a decision policy for a high stakes classification pipeline where interpretability and conditional feature handling are paramount, which algorithm that yields hierarchical, rule based partitions of feature space is most suitable?",
    "options": ["Linear Regression", "Decision Tree", "K-Means", "Apriori"],
    "answer": "Decision Tree",
    "keyword": "Classification" },
  {"question": "Which end to end ecosystem provides graph optimizations, distributed training primitives, and model serialization formats tailored for productionizing large scale differentiable programs?",
    "options": ["TensorFlow", "Matplotlib", "NumPy", "Pandas"],
    "answer": "TensorFlow",
    "keyword": "Deep Learning" },
  {"question": "When assessing a classifier deployed in an environment with extreme class imbalance and asymmetric operational costs, which single metric synthesizes precision and recall to reflect tradeoffs between false positives and false negatives?",
    "options": ["Accuracy", "Precision", "Recall", "F1-Score"],
    "answer": "F1-Score",
    "keyword": "Model Evaluation"},
  { "question": "In deep architectures where co adaptation of units must be discouraged to improve generalization under limited labeled data, which stochastic technique randomly omits activations during training to reduce overfitting?",
    "options": ["Dropout", "Batch Normalization", "Gradient Descent", "Feature Scaling"],
    "answer": "Dropout",
    "keyword": "Regularization"},
  {"question": "For stabilizing training of large models with sparse and noisy gradients while adapting per parameter learning rates and momentum estimates, which optimizer that combines first and second moment estimates is typically chosen?",
    "options": ["Adam", "K-Means", "Apriori", "Naive Bayes"],
    "answer": "Adam",
    "keyword": "Optimization"},
  {"question": "You are given a high dimensional feature matrix with multicollinearity and noise from heterogeneous sensors; design an online preprocessing and model update pipeline that detects drift, applies incremental projections to maintain representativeness, and minimizes serving latency — which method would you use for projection?",
    "options": ["PCA", "Regression", "Clustering", "Sampling"],
    "answer": "PCA",
    "keyword": "Dimensionality Reduction"},
  {"question": "You must integrate a principal component based dimensionality reduction step into a heterogeneous ETL workflow ensuring 95% variance retention and reproducible transformations across environments; which technique will you apply to reduce collinearity and noise?",
    "options": ["PCA", "Regression", "Clustering", "Sampling"],
    "answer": "PCA",
    "keyword": "Dimensionality Reduction"},
  {"question": "You must deploy a model that requires low latency inference on edge devices with quantization and pruning pipelines while preserving accuracy; which activation choice for hidden layers mitigates vanishing gradients and supports efficient integer quantization?",
    "options": ["Sigmoid", "ReLU", "Softmax", "Linear"],
    "answer": "ReLU",
    "keyword": "Activation Function"},
  {"question": "Given an imbalanced streaming dataset you need to implement an online learning workflow with periodic recalibration, drift detection, and threshold tuning for operational alerts; which metric should you optimize to balance precision and recall?",
    "options": ["Accuracy", "Precision", "Recall", "F1-Score"],
    "answer": "F1-Score",
    "keyword": "Model Evaluation"},
  {"question": "You are implementing an off policy agent for a discrete action environment with experience buffering, prioritized replay, and stability concerns; which algorithm updates action value estimates using temporal difference learning and is appropriate for this setup?",
    "options": ["Q-Learning", "K-Means", "Apriori", "Naive Bayes"],
    "answer": "Q-Learning",
    "keyword": "Reinforcement Learning"}
],
    "Web Developer": [
  {"question": "When authoring content that must convey document landmarks, semantic roles, and heading hierarchy for assistive technologies and search indexers while minimizing presentational markup, which markup language provides structural elements and ARIA integration to express document semantics?",
    "options": ["HTML", "CSS", "JavaScript", "Python"],
    "answer": "HTML",
    "keyword": "HTML"},
  {"question": "In a design system that prioritizes critical rendering path optimization, selector specificity management, and responsive adaptation across the viewport spectrum, which stylesheet language expresses cascading rules, box model constraints, and media query declarations?",
    "options": ["HTML", "CSS", "JavaScript", "SQL"],
    "answer": "CSS",
    "keyword": "CSS"},
  {"question": "When implementing progressive enhancement for resilient client side behavior—handling asynchronous I/O, event delegation, and nonblocking UI updates across legacy and modern browsers—which scripting language orchestrates DOM mutation and runtime logic?",
    "options": ["HTML", "CSS", "JavaScript", "PHP"],
    "answer": "JavaScript",
    "keyword": "JavaScript"},
  {"question": "For building large scale componentized interfaces requiring a declarative component model, virtual DOM diffing, hydration for server side rendering, and an ecosystem for state and routing, which front end library is commonly adopted?",
    "options": ["React", "Django", "Flask", "Spring"],
    "answer": "React",
    "keyword": "Front-End Framework"},
  {"question": "When mandating end to end confidentiality and integrity for browser clients and APIs by negotiating cipher suites, validating X.509 certificates, and enforcing HSTS and secure cookie attributes, which protocol variant is required at the transport layer?",
    "options": ["HTTP", "HTTPS", "FTP", "SMTP"],
    "answer": "HTTPS",
    "keyword": "Web Security"},
  {"question": "You are migrating an OLTP system and must design a transactional model with row level locking, index strategy for join performance, and failover replication; which RDBMS is commonly chosen for ACID compliance and widespread web integration?",
    "options": ["MySQL", "Excel", "Photoshop", "MongoDB"],
    "answer": "MySQL",
    "keyword": "Database"},
  {"question": "Your team must coordinate feature branches, resolve merge conflicts across long lived releases, and implement an atomic CI workflow with rebases and cherry picks; which distributed version control system provides branching, rewrite history, and decentralized collaboration?",
    "options": ["Git", "Docker", "Jenkins", "Kubernetes"],
    "answer": "Git",
    "keyword": "Version Control"},
  {"question": "When evaluating backend runtimes for microservices considering event loops, thread pools, ecosystem maturity, and deployment constraints, which set of technologies including interpreted scripting, nonblocking I/O, and traditional server frameworks should you consider?",
    "options": ["PHP", "JavaScript (Node.js)", "Python", "All of the above"],
    "answer": "All of the above",
    "keyword": "Backend Development"},
  {"question": "You must implement responsive imagery with art direction, format negotiation, and lazy loading to optimize the first meaningful paint and bandwidth; which HTML element is semantically appropriate for referencing and providing alt text for visual assets?",
    "options": ["<img>", "<div>", "<span>", "<link>"],
    "answer": "<img>",
    "keyword": "HTML"},
  {"question": "To ensure typographic accessibility and themeable foregrounds across the UI while meeting contrast requirements and allowing runtime user adjustments, which CSS property directly controls foreground hue for inline and block text nodes?",
    "options": ["color", "background-color", "font-size", "text-align"],
    "answer": "color",
    "keyword": "CSS"}
],
    "Network Engineer": [
  {"question": "When designing interdomain connectivity that requires policy based path selection, next hop resolution, and packet forwarding across autonomous systems, which device is responsible for making forwarding decisions between distinct IP networks?",
    "options": ["Switch", "Router", "Hub", "Firewall"],
    "answer": "Router",
    "keyword": "Routing"},
  {"question": "In a secure operations workflow that mandates encrypted remote administration, key exchange, and secure file transfer for network appliances, which protocol provides an authenticated, encrypted channel for command execution and file operations?",
    "options": ["FTP", "SSH", "Telnet", "SMTP"],
    "answer": "SSH",
    "keyword": "Security"},
  {"question": "When analyzing where logical addressing, fragmentation, and inter network path selection occur within the OSI conceptual model, which layer is primarily responsible for routing packets between disparate network segments?",
    "options": ["Data Link", "Network", "Transport", "Application"],
    "answer": "Network",
    "keyword": "OSI Model"},
  {"question": "For a global service that must resolve human readable hostnames to routable IP addresses, support zone delegation, and provide record types such as A, AAAA, and MX, which protocol or service performs this name to address translation?",
    "options": ["DNS", "DHCP", "HTTP", "SMTP"],
    "answer": "DNS",
    "keyword": "DNS"},
  {"question": "When provisioning thousands of ephemeral VMs in a cloud environment and you need lease management, option provisioning, and address reservation to automate host configuration, which protocol dynamically assigns IP configuration to hosts?",
    "options": ["DNS", "DHCP", "FTP", "SNMP"],
    "answer": "DHCP",
    "keyword": "DHCP"},
  { "question": "You are consolidating perimeter defenses and must enforce stateful inspection, application layer policies, and NAT while blocking unauthorized flows; which device enforces rule based traffic filtering and policy enforcement at the network edge?",
    "options": ["Router", "Firewall", "Switch", "Hub"],
    "answer": "Firewall",
    "keyword": "Security"},
  {"question": "You must design an outbound mail relay that respects MX priorities, supports STARTTLS for opportunistic encryption, and integrates with spam filtering; which protocol is used to transfer messages between mail transfer agents?",
    "options": ["SMTP", "HTTP", "FTP", "SNMP"],
    "answer": "SMTP",
    "keyword": "Email"},
  {"question": "When selecting a deterministic topology for an industrial control network that requires token passing and predictable latency for cyclic traffic, which physical/logical topology connects nodes in a closed sequential loop?",
    "options": ["Star", "Bus", "Ring", "Mesh"],
    "answer": "Ring",
    "keyword": "Topology"},
  {"question": "For an application that requires ordered, reliable delivery with congestion control and retransmission semantics over an IP network, which transport protocol provides connection orientation, sequencing, and acknowledgements?",
    "options": ["TCP", "UDP", "IP", "ICMP"],
    "answer": "TCP",
    "keyword": "Transport"},
  {"question": "In a campus wiring design where cost, ease of termination, and support for twisted pair Ethernet standards up to 1 Gbps are required, which cable type is the conventional choice for horizontal LAN cabling?",
    "options": ["Coaxial", "Fiber Optic", "Twisted Pair", "HDMI"],
    "answer": "Twisted Pair",
    "keyword": "Cabling"}
],
    "Cybersecurity Analyst": [
  {"question": "When an adversary leverages a distributed network of compromised hosts to saturate a service's ingress capacity and exploit asymmetric resource consumption for denial of legitimate access, which attack class best describes this threat?",
    "options": ["Phishing", "DDoS", "SQL Injection", "Man-in-the-Middle"],
    "answer": "DDoS",
    "keyword": "Threats"},
  {"question": "In a regime where confidentiality must be preserved across untrusted channels by transforming plaintext into ciphertext using reversible algorithms and key management, which practice ensures data remains unreadable without possession of the appropriate secret?",
    "options": ["Hashing", "Encryption", "Compression", "Tokenization"],
    "answer": "Encryption",
    "keyword": "Cryptography"},
  {"question": "Which comprehensive, risk based framework prescribes controls, assessment procedures, and implementation tiers to guide national and organizational information security programs and maturity assessments?",
    "options": ["NIST", "Agile", "ITIL", "Scrum"],
    "answer": "NIST",
    "keyword": "Governance"},
  {"question": "When performing active reconnaissance to enumerate open ports, fingerprint services, and identify exploitable networked hosts prior to vulnerability validation, which tool is widely used for systematic network scanning and service discovery?",
    "options": ["Wireshark", "Nmap", "Git", "Docker"],
    "answer": "Nmap",
    "keyword": "Vulnerability Assessment"},
  {"question": "In a multi factor authentication design that separates knowledge, inherence, and possession, which factor corresponds to a physical or logical artifact issued to a user that can be presented to prove identity?",
    "options": ["Password", "Security token", "Fingerprint", "Passphrase"],
    "answer": "Security token",
    "keyword": "Authentication"},
  {"question": "You are tasked with designing a monitoring architecture that must detect lateral movement, anomalous process spawning, and signatureless attacks across segmented networks; which class of control is specifically intended to generate alerts on suspicious activity for incident response teams?",
    "options": ["IDS", "Firewall", "Load Balancer", "Proxy"],
    "answer": "IDS",
    "keyword": "Monitoring" },
  {"question": "During a simulated red team engagement you observe a credential harvesting page that mimics a corporate login portal and uses social engineering to solicit user secrets; which attack vector best characterizes this deception?",
    "options": ["Phishing", "DDoS", "Brute Force", "XSS"],
    "answer": "Phishing",
    "keyword": "Social Engineering"},
  {"question": "When advising a payments platform on regulatory and technical controls for cardholder data protection, which standard prescribes requirements for network segmentation, encryption of PAN, and regular penetration testing to reduce fraud risk?",
    "options": ["HIPAA", "PCI DSS", "GDPR", "ISO 27001"],
    "answer": "PCI DSS",
    "keyword": "Compliance"},
  {"question": "You must implement a tamper evident pipeline for delivered artifacts where any bit level modification is detectable during integrity checks; which cryptographic primitive produces fixed length digests used to verify file integrity?",
    "options": ["Hashing", "Encryption", "Compression", "Obfuscation"],
    "answer": "Hashing",
    "keyword": "Integrity"},
  {"question": "Designing an enterprise access model to limit blast radius and reduce privilege escalation opportunities requires assigning users only the rights necessary to perform their duties; which security principle encapsulates this approach?",
    "options": ["Defense in Depth", "Least Privilege", "Zero Trust", "Need to Know"],
    "answer": "Least Privilege",
    "keyword": "Access Control"}
],
    "Business Intelligence Developer": [
  {"question": "When designing an executive dashboard that must surface security posture trends while preserving row level access controls and minimizing query latency for on demand forensic queries, which interactive visualization tool is widely used to assemble governed, role aware dashboards?",
    "options": ["Tableau", "Hadoop", "Spark", "Kubernetes"],
    "answer": "Tableau",
    "keyword": "Visualization"},
  {"question": "When authoring parameterized queries to extract audit trails from normalized event stores while preventing injection and ensuring predicate pushdown for planner optimization, which language is commonly used to express these relational queries?",
    "options": ["SQL", "HTML", "CSS", "JavaScript"],
    "answer": "SQL",
    "keyword": "SQL"},
  {"question": "Inanarchitecturethatmustconsolidatelogstreams,identityattributes,andtransactionalrecordsfromheterogeneoussecurityandbusinesssystemsintoasingleanalyticfabric,whichETLconceptrefersspecificallytotheactofcombiningandharmonizingthesediversedatasources?",
    "options": ["Extraction", "Transformation", "Loading", "Integration"],
    "answer": "Integration",
    "keyword": "ETL"},
  {"question": "Whenyouneedapersistentanalyticalstorethatsupportscomplexad hocjoins,time seriesretentionpolicies,andgovernedaccessforsecurityanalyticswhichstoragemodelisoptimizedforlarge scalereportingandOLAPworkloads?",
    "options": ["Data Warehouse", "OLTP Database", "Key-Value Store", "Graph DB"],
    "answer": "Data Warehouse",
    "keyword": "Data Warehousing"},
  {"question": "Fordesigninganaudit centricschemathatfacilitatesfastslice and diceanalysisacrossevents,actors,andassetswhilesupportingintuitivebusinessuserqueries,whichdimensionalmodelusesfacttablesjoinedtoconformeddimensionstypicallycalleda?",
    "options": ["Star Schema", "Snowflake", "Third Normal Form", "Flat File"],
    "answer": "Star Schema",
    "keyword": "Modeling"},
  {"question": "Youmustcreateanomaly scoringlogicthatcombineseventfrequency,entropy basedfeatureweights,andtime decayintoasinglenumericindicatorusedacrosstheBIstack;whichmetrictyperepresentsthiscalculatedfieldusedinaggregationsandvisualfilters?",
    "options": ["Measure", "Dimension", "Attribute", "Identifier"],
    "answer": "Measure",
    "keyword": "Metrics"},
  {"question": "Aspartofamicrosoft centricsecurityreportinginitiativeyouareaskedtobuildanoperationalplaybookdashboardwithrow levelsecurity,scheduledrefreshes,andintegrationwithAzureADwhichMicrosofttooliscommonlyusedforauthoringandpublishingsuchBIdashboards?",
    "options": ["Power BI", "Excel", "Word", "Access"],
    "answer": "Power BI",
    "keyword": "Visualization"},
  {"question": "Youneedtoaccelerateincident responsequeriesbyprecomputingsession levelaggregatesandtop Nattackersperwindowsoanalystscanpivotinstantlywhichdatabasefeatureimprovesqueryspeedviapre aggregationandperiodicrefresh?",
    "options": ["Indexing", "Caching", "Materialized Views", "Partitioning"],
    "answer": "Materialized Views",
    "keyword": "Performance" },
  {"question": "Wheningestingstructuredandsemi structuredsecuritytelemetryfromfirewalls,IDS,andsaasAPIsintoyouranalyticspipelineyoumustchooseanexchangeformatthatpreservesnestedattributes,timestamps,andschema on readcompatibilitywhichformatiscommonlyused?",
    "options": ["JSON", "PNG", "MP3", "PDF"],
    "answer": "JSON",
    "keyword": "Data Exchange"},
  {"question": "Designinganenterprisedata governanceprogramtoensureincidentdatasetsareaccurate,consistent,andfit for decision makingrequiresprofiling,validationrules,andlineage;whichconceptencapsulatestheseactivitiesandensurestrustinthedata?",
    "options": ["Data Quality", "Data Lake", "Data Masking", "Data Drift"],
    "answer": "Data Quality",
    "keyword": "Governance"}
],
}
# Resource connecting for keywords
resources = {
    "Python": "https://www.learnpython.org/",
    "Pandas": "https://pandas.pydata.org/docs/getting_started/index.html",
    "Statistics": "https://www.khanacademy.org/math/statistics-probability",
    "Machine Learning": "https://www.coursera.org/learn/machine-learning",
    "TensorFlow": "https://www.tensorflow.org/tutorials",
    "PyTorch": "https://pytorch.org/tutorials/",
    "SQL": "https://www.w3schools.com/sql/",
    "Tableau": "https://www.tableau.com/learn/training",
    "AWS": "https://aws.amazon.com/training/",
    "Spark": "https://spark.apache.org/docs/latest/",
    "JavaScript": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
    "React": "https://react.dev/learn",
    "Node.js": "https://nodejs.org/en/learn",
    "MongoDB": "https://learn.mongodb.com/",
    "Git": "https://git-scm.com/doc",
    "CI/CD": "https://www.redhat.com/en/topics/devops/what-is-ci-cd",
    "DNS": "https://www.cloudflare.com/learning/dns/what-is-dns/",
    "TCP/IP": "https://www.geeksforgeeks.org/tcp-ip-model/",
    "VPN": "https://www.cisco.com/c/en/us/products/security/vpn-endpoint-security-clients/what-is-vpn.html",
    "IDS": "https://www.imperva.com/learn/application-security/intrusion-detection-system-ids/",
    "IPS": "https://www.imperva.com/learn/application-security/intrusion-prevention-system-ips/",
    "Phishing": "https://www.cisa.gov/news-events/news/avoid-phishing-attacks",
    "SIEM": "https://www.ibm.com/topics/siem",
    "Pen Testing": "https://www.offensive-security.com/pwk-oscp/",
    "ISO 27001": "https://www.iso.org/isoiec-27001-information-security.html",
    "Power BI": "https://learn.microsoft.com/en-us/power-bi/",
    "Looker": "https://cloud.google.com/looker/docs",
    "ETL": "https://www.talend.com/resources/what-is-etl/",
    "Data Modeling": "https://www.ibm.com/topics/data-modeling",
    "Reporting": "https://www.tableau.com/learn/articles/business-reporting",
    "MLOps": "https://ml-ops.org/",
    "Neural Networks": "https://www.deeplearning.ai/resources/",
}
# Stage 3 : Assessment Questions
if st.session_state["stage"] == "questions":
    role = st.session_state.get("role")
    if not role or role not in role_questions:
        st.error("Invalid role selected. Please go back and select a role.")
        if st.button("Back to Role Selection"):
            st.session_state["stage"] = "select_role"
            st.rerun()
    else:
        mcqs = role_questions[role]
        st.subheader(f"Proficiency Test: {role}")
        st.session_state.setdefault("answers", {})

        for idx, q in enumerate(mcqs, start=1):
            widget_key = f"{role}_{idx}"
            options = ["-- Select an answer --"] + q["options"]
            default = st.session_state["answers"].get(widget_key, "-- Select an answer --")
            try:
                default_index = options.index(default)
            except ValueError:
                default_index = 0
            choice = st.radio(f"Q{idx}. {q['question']}", options, index=default_index, key=widget_key)
            st.session_state["answers"][widget_key] = choice

        # Navigation buttons
        cols = st.columns([1, 1, 1])
        with cols[0]:
            if st.button("◀ Back to Role Selection"):
                st.session_state["stage"] = "select_role"
                st.rerun()

        with cols[2]:
            if st.button("Submit Assessment ➡"):
                score = 0
                incorrect_keywords = set()
                for idx, q in enumerate(mcqs, start=1):
                    widget_key = f"{role}_{idx}"
                    ans = st.session_state["answers"].get(widget_key, "-- Select an answer --")
                    if ans != "-- Select an answer --":
                        if ans == q["answer"]:
                            score += 1
                        else:
                            incorrect_keywords.add(q.get("keyword", "General"))
                st.session_state["score"] = score
                st.session_state["incorrect_keywords"] = sorted(list(incorrect_keywords))
                st.session_state["stage"] = "results"
                st.rerun()

# Stage 4: Results Display
if st.session_state["stage"] == "results":
    role = st.session_state.get("role")
    mcqs = role_questions.get(role, []) if role else []
    score = st.session_state.get("score", 0)
    incorrect_keywords = st.session_state.get("incorrect_keywords", [])

    st.title("📊 Assessment Grades")
    st.write(f"⌛ Final Score: **{score}/{len(mcqs)}**")

    st.subheader("🎯 Performance Matters")
    if incorrect_keywords:
        st.write("📝 Areas to Improve:")
        for kw in incorrect_keywords:
            url = resources.get(kw, "https://www.coursera.org")
            st.write(f"- **{kw}**: [Upskill here]({url})")
        st.info("You can now check out the resources.")
    else:
        st.success("Excellent! You have a strong foundation.")

    # Navigation buttons
    cols = st.columns([1, 1, 1])
    with cols[0]:
        if st.button("◀ Back to Questions"):
            st.session_state["stage"] = "questions"
            st.rerun()
    with cols[1]:
        if st.button("◀ Back to Role Selection"):
            st.session_state["stage"] = "select_role"
            st.rerun()
    with cols[2]:
        if st.button("Next ➡"):
            st.session_state["stage"] = "feedback"
            st.rerun()

# Stage 5: Feedback
if st.session_state["stage"] == "feedback":
    role = st.session_state.get("role", "Tech Professional")
    score = st.session_state.get("score", 0)
    incorrect_keywords = st.session_state.get("incorrect_keywords", [])
    # Model Action
    def generate_feedback(role, score, incorrect_keywords):
        prompt = f"""
        You are a career coach speaking to someone preparing for the role of {role}.
        They scored {score} in their assessment.
        Their weak areas are: {', '.join(incorrect_keywords) if incorrect_keywords else 'None'}.
        Provide a short, conversational summary:
        - Praise their strengths
        - Suggest improvements for weak areas
        - End with encouragement
        """
        response = client.chat_completion(
            model="zai-org/GLM-4.7-Flash",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=400
        )
        return response.choices[0].message["content"]

    if not st.session_state.get("feedback_text"):
        feedback_text = generate_feedback(role, score, incorrect_keywords)
        st.session_state["feedback_text"] = feedback_text

    st.subheader(f"💬 Feedback Summary for {role}")
    st.write(st.session_state["feedback_text"])
    user_followup = st.text_input("Type your question here...")
    # Follow-up interaction with user
    if user_followup:
        def generate_followup(role, question):
            prompt = f"""
            You are a career coach guiding someone preparing for the role of {role}.
            The user asks: "{question}"
            Respond in a supportive, practical, and conversational way.
            """
            response = client.chat_completion(
                model="zai-org/GLM-4.7-Flash",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400
            )
            return response.choices[0].message["content"]

        followup_response = generate_followup(role, user_followup)
        st.info(followup_response)

    if st.button("➡ Proceed to Completion"):
        st.session_state["stage"] = "completion"
        st.rerun()

#  Stage 6: Completion 
if st.session_state["stage"] == "completion":
    st.title("🎉 Keep up with your Effort, All the Best!")
    st.success("You have successfully completed the Tech Assessment!")
    st.balloons()

    if st.button("🔄 Start Over"):
        st.session_state["stage"] = "greeting"
        st.session_state["role"] = None
        st.session_state["answers"] = {}
        st.session_state["feedback_text"] = None
        st.rerun()

knowledge_base = {
        "Python": "Python is a programming language widely used for data science, web development, and automation.",
        "Pandas": "Pandas is a Python library for data manipulation and analysis, especially with tabular data.",
        "Statistics": "Statistics involves collecting, analyzing, and interpreting data to make decisions.",
        "Machine Learning": "Machine Learning is the study of algorithms that learn patterns from data.",
        "TensorFlow": "TensorFlow is a deep learning framework for building and training neural networks.",
        "PyTorch": "PyTorch is a deep learning framework used for building and training neural networks.",
        "SQL": "SQL is a language used to query and manage relational databases.",
        "Tableau": "Tableau is a data visualization tool for creating interactive dashboards.",
        "AWS": "Amazon Web Services (AWS) is a cloud computing platform.",
        "Spark": "Apache Spark is a big data framework for distributed computing and large-scale data processing.",
        "JavaScript": "JavaScript is a programming language for building interactive web applications.",
        "React": "React is a JavaScript library for building user interfaces.",
        "Node.js": "Node.js is a runtime environment for executing JavaScript on the server side.",
        "MongoDB": "MongoDB is a NoSQL database for storing unstructured data.",
        "Git": "Git is a version control system used to track code changes.",
        "CI/CD": "CI/CD refers to Continuous Integration and Continuous Deployment in DevOps.",
        "DNS": "DNS (Domain Name System) translates domain names into IP addresses.",
        "TCP/IP": "TCP/IP is the fundamental communication protocol of the internet.",
        "VPN": "A VPN (Virtual Private Network) secures remote access to networks.",
        "IDS": "IDS (Intrusion Detection System) monitors traffic for suspicious activity.",
        "IPS": "IPS (Intrusion Prevention System) blocks malicious traffic.",
        "Phishing": "Phishing is a cyberattack tricking users into revealing sensitive information.",
        "SIEM": "SIEM (Security Information and Event Management) aggregates and analyzes security logs.",
        "Pen Testing": "Penetration Testing simulates attacks to find vulnerabilities.",
        "ISO 27001": "ISO 27001 is an international standard for information security management.",
        "Power BI": "Power BI is Microsoft's business intelligence and visualization tool.",
        "Looker": "Looker is Google's BI and analytics platform.",
        "ETL": "ETL (Extract, Transform, Load) is a process for moving and cleaning data.",
        "Data Modeling": "Data Modeling is the process of structuring data for analysis.",
        "Reporting": "Reporting involves creating summaries and dashboards from data.",
        "MLOps": "MLOps is the practice of managing ML lifecycle and deployment.",
        "Neural Networks": "Neural Networks are algorithms inspired by the human brain for deep learning."
    }

# Sidebar chatbot
with st.sidebar:
    st.title("💬 Talk with Techy")
    
    if st.session_state["stage"] == "greeting":
        st.info("👋 Welcome! You can ask me about any tech concept while you explore.")
    elif st.session_state["stage"] == "questions":
        st.info("📚 Stuck on a question? Ask me here for hints.")
    elif st.session_state["stage"] == "results":
        st.info("📊 Curious about your weak areas? Ask me for explanations.")
    else:
        st.info("💡 Keep learning! Ask me about any resource.")

# Sidebar colour customization

st.markdown(
    """
    <style>
    /* Sidebar background */
    [data-testid="stSidebar"] {
        background-color: #0A1F44 !important;
    }

    /* Sidebar static text (labels, headings, etc.) */
    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* Sidebar input box typed text */
    [data-testid="stSidebar"] input {
        color: black !important;
    }

    /* Sidebar input box placeholder text */
    [data-testid="stSidebar"] input::placeholder {
        color: black !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

with st.sidebar:
    st.markdown("💡Suggestions :")
    example_questions = [
        "What is Pandas used for?",
        "Explain machine learning",
        "What is SQL?"
    ]
    
    for question in example_questions:
        if st.button(f" {question}", key=f"example_{question}"):
            st.session_state.user_input_query = question
            st.rerun()
    
    st.markdown("---")
    
    # Initialize user_input_query if not exists
    if "user_input_query" not in st.session_state:
        st.session_state.user_input_query = ""
    
# User input
user_query = st.sidebar.text_input("Your question:", key="user_input_query",placeholder="Ask me about Python, SQL, ML...")

if user_query:
    # Detect keywords from knowledge base and resources
    detected_keywords = []
    user_query_lower = user_query.lower()
    
    # Check knowledge base keywords
    for kb_keyword in knowledge_base.keys():
        if kb_keyword.lower() in user_query_lower:
            detected_keywords.append(kb_keyword)
    
    # Check resource keywords
    for res_keyword in keyword_to_resource.keys():
        if res_keyword.lower() in user_query_lower and res_keyword not in detected_keywords:
            detected_keywords.append(res_keyword)
    
    if detected_keywords:
        # Show answer from knowledge base and related resources
        st.sidebar.success("Techy Says:")
        
        # Show answer for first detected keyword
        for kw in detected_keywords[:1]:
            if kw in knowledge_base:
                st.sidebar.write(f"**{kw}:** {knowledge_base[kw]}")
        
        # Show related resources
        found_resources = []
        for kw in detected_keywords:
            resource_name = keyword_to_resource.get(kw)
            if resource_name and resource_name not in found_resources:
                found_resources.append(resource_name)
        
        if found_resources:
            st.sidebar.markdown("---")
            st.sidebar.write("📚 Related Resources:")
            for res in found_resources[:3]:  # Show top 3 resources
                resource_url = resources_analysis.get(res, "https://www.coursera.org")
                st.sidebar.write(f"- [{res}]({resource_url})")
    else:
        st.sidebar.warning("Techy couldn't find relevant information. Please try asking about another topic.")

