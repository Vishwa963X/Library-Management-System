"""B.Tech ke branches aur unke subjects ki list.
Naya subject chahiye to bas yahan list me add kar dein."""

BRANCHES = {
    "First Year (Common)": [
        "Engineering Mathematics", "Engineering Physics", "Engineering Chemistry",
        "Basic Electrical Engineering", "Programming for Problem Solving",
        "Engineering Graphics", "Communication Skills", "Environmental Science",
    ],
    "Computer Science (CSE)": [
        "Data Structures", "Design & Analysis of Algorithms", "Database Management Systems",
        "Operating Systems", "Computer Networks", "Theory of Computation",
        "Compiler Design", "Software Engineering", "Computer Organization & Architecture",
        "Object Oriented Programming", "Machine Learning", "Artificial Intelligence",
        "Web Technologies", "Cloud Computing", "Cyber Security",
    ],
    "Electronics & Communication (ECE)": [
        "Analog Electronics", "Digital Electronics", "Signals & Systems", "Network Theory",
        "Electromagnetic Waves", "Analog & Digital Communication", "Microprocessors",
        "VLSI Design", "Control Systems", "Digital Signal Processing",
    ],
    "Electrical (EE)": [
        "Circuit Theory", "Electrical Machines", "Power Systems", "Power Electronics",
        "Control Systems", "Electrical Measurements", "Electromagnetic Fields",
        "Switchgear & Protection",
    ],
    "Mechanical (ME)": [
        "Thermodynamics", "Fluid Mechanics", "Strength of Materials", "Theory of Machines",
        "Manufacturing Processes", "Heat Transfer", "Machine Design", "IC Engines", "CAD/CAM",
    ],
    "Civil (CE)": [
        "Surveying", "Structural Analysis", "Concrete Technology", "Geotechnical Engineering",
        "Transportation Engineering", "Environmental Engineering", "Hydrology",
        "Design of RCC Structures",
    ],
}

# Sample data (option 11 se load hota hai): (title, author, isbn, copies, branch, subject)
SAMPLE_BOOKS = [
    ("Higher Engineering Mathematics", "B.S. Grewal", "S-1001", 3, "First Year (Common)", "Engineering Mathematics"),
    ("Let Us C", "Yashavant Kanetkar", "S-1002", 4, "First Year (Common)", "Programming for Problem Solving"),
    ("Data Structures Using C", "Reema Thareja", "S-2001", 3, "Computer Science (CSE)", "Data Structures"),
    ("Introduction to Algorithms", "Cormen", "S-2002", 2, "Computer Science (CSE)", "Design & Analysis of Algorithms"),
    ("Database System Concepts", "Silberschatz", "S-2003", 3, "Computer Science (CSE)", "Database Management Systems"),
    ("Operating System Concepts", "Galvin", "S-2004", 2, "Computer Science (CSE)", "Operating Systems"),
    ("Computer Networks", "Andrew Tanenbaum", "S-2005", 2, "Computer Science (CSE)", "Computer Networks"),
    ("Digital Design", "Morris Mano", "S-3001", 3, "Electronics & Communication (ECE)", "Digital Electronics"),
    ("Signals and Systems", "Oppenheim", "S-3002", 2, "Electronics & Communication (ECE)", "Signals & Systems"),
    ("Electrical Machines", "P.S. Bimbhra", "S-4001", 2, "Electrical (EE)", "Electrical Machines"),
    ("Engineering Thermodynamics", "P.K. Nag", "S-5001", 3, "Mechanical (ME)", "Thermodynamics"),
    ("Surveying Vol. 1", "B.C. Punmia", "S-6001", 2, "Civil (CE)", "Surveying"),
]
