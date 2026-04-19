import shutil
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}
ET.register_namespace("w", W_NS)


ROOT = Path(r"C:\xampp\htdocs\school-management-system-main")
TEMPLATE = Path(
    r"C:\Users\SAROJ KUMAR\Downloads\Template_for_content_preparation_(Project_Report)-452-Cimage College (1).docx"
)
OUTPUT = ROOT / "School_Management_System_Project_Report.docx"

AUTHOR_NAME = "Saroj Kumar"
REG_NO = "________________"
PROJECT_TITLE = "School Management System"
FULL_TITLE = "WEB-BASED SCHOOL MANAGEMENT SYSTEM"
CURRENT_DATE = datetime.now().strftime("%d/%m/%Y")


def qn(tag: str) -> str:
    return f"{{{W_NS}}}{tag}"


def paragraph_text(paragraph) -> str:
    return "".join(node.text or "" for node in paragraph.findall(".//w:t", NS)).strip()


def set_paragraph_text(paragraph, text: str) -> None:
    text_nodes = paragraph.findall(".//w:t", NS)
    if text_nodes:
        text_nodes[0].text = text
        for node in text_nodes[1:]:
            node.text = ""
        return

    run = paragraph.find("w:r", NS)
    if run is None:
        run = ET.SubElement(paragraph, qn("r"))
    text_node = ET.SubElement(run, qn("t"))
    text_node.text = text


def replace_in_all_text_nodes(root) -> None:
    replacements = {
        "“<Write your Project Title>”": f'"{PROJECT_TITLE}"',
        "<Write your Project Title>": PROJECT_TITLE,
        "<your project title>": PROJECT_TITLE,
        "<your project title": PROJECT_TITLE,
        "<Your Name>": AUTHOR_NAME,
        "<your name>": AUTHOR_NAME,
        "<your registration no.>": REG_NO,
        "<your registration number>": REG_NO,
        "<your reg. no.>": REG_NO,
        "<your reg. no>": REG_NO,
        "<your reg no.>": REG_NO,
        "DATE:…………………": f"DATE: {CURRENT_DATE}",
    }

    for node in root.findall(".//w:t", NS):
        value = node.text or ""
        for old, new in replacements.items():
            if old in value:
                value = value.replace(old, new)
        node.text = value


def non_empty_body_paragraphs(body):
    paragraphs = []
    count = 0
    for child in body:
        if child.tag != qn("p"):
            continue
        if paragraph_text(child):
            count += 1
            paragraphs.append((count, child))
    return paragraphs


def update_front_tables(root) -> None:
    for node in root.findall(".//w:t", NS):
        value = node.text or ""
        value = value.replace("452 – Cimage College, Patna", "452 - Cimage College, Patna")
        node.text = value


def apply_body_map(body) -> None:
    body_map = {
        1: f'"{FULL_TITLE}"',
        2: "A",
        3: "Project Report",
        4: "Submitted in partial fulfillment of the requirement for the award of Degree of",
        5: "Bachelor of Computer Applications",
        6: "Submitted to",
        8: "452 - Cimage College, Patna",
        9: "Department of Computer Science & Applications",
        10: "Session 2023-2026",
        11: f"DATE: {CURRENT_DATE}",
        12: "CERTIFICATE",
        13: (
            f'This is to certify that the work embodied in this project entitled "{PROJECT_TITLE}", '
            f'being submitted by {AUTHOR_NAME} ({REG_NO}) in partial fulfillment of the requirement '
            'for the award of "Bachelor of Computer Applications", is a genuine project work carried '
            "out under proper guidance and supervision."
        ),
        15: "Cimage College, Patna",
        16: "Department of Computer Science & Applications",
        17: "Session 2023-2026",
        18: f"Date: {CURRENT_DATE}",
        19: "APPROVAL CERTIFICATE",
        20: f'The project report entitled "{PROJECT_TITLE}", being submitted by',
        21: (
            f'{AUTHOR_NAME} ({REG_NO}) has been examined by us and is hereby approved for the award '
            'of the degree "Bachelor of Computer Applications". The work reflects a practical web-based '
            "implementation of a multi-role academic information system."
        ),
        24: "Cimage College, Patna",
        25: "Department of Computer Science & Applications",
        26: "Session 2023-2026",
        27: f"Date: {CURRENT_DATE}",
        28: "DECLARATION",
        29: (
            f'I, {AUTHOR_NAME}, hereby declare that the work presented in the project report entitled '
            f'"{PROJECT_TITLE}" is an original work completed for academic purposes and has not been '
            "submitted elsewhere for any other degree or diploma."
        ),
        30: f"{AUTHOR_NAME}  Registration No : {REG_NO}  BCA 3rd Year",
        31: "Session-2023-2026",
        32: "ACKNOWLEDGEMENT",
        33: '"A journey is easier when you travel together. Interdependence is certainly more valuable than independence."',
        34: (
            "I express my sincere gratitude to my project guides and faculty mentors for their continuous "
            "guidance, encouragement, and valuable suggestions during the development of this project."
        ),
        35: (
            "Their support helped me transform the project idea into a working application that addresses "
            "real school administration needs such as registration, approval workflows, scheduling, grading, "
            "and user management."
        ),
        36: (
            '"The completion of any project depends upon the cooperation, coordination, and combined efforts '
            'of several resources of knowledge, inspiration, and energy."'
        ),
        37: (
            "I also thank the department, college administration, and all staff members who created a positive "
            "learning environment and provided the infrastructure required to complete this work."
        ),
        38: (
            "Special thanks are due to my classmates and friends for their feedback, testing support, and "
            "motivation throughout the project lifecycle."
        ),
        39: (
            "The project benefitted from repeated improvements in interface design, database structure, "
            "and role-based workflows because of this collaborative support."
        ),
        40: (
            "Finally, I am deeply thankful to my family for their patience, encouragement, and moral support "
            "during the preparation of this project report."
        ),
        41: f"({AUTHOR_NAME})",
        42: f"Registration No : {REG_NO}",
        43: "BCA 3rd Year",
        44: "Session-2023-2026",
        46: PROJECT_TITLE.upper(),
        47: "INTRODUCTION",
        48: (
            f'The "{PROJECT_TITLE}" is a web-based application designed to digitalize major academic and '
            "administrative workflows of an institution. The system is implemented using HTML, CSS, JavaScript, "
            "PHP, and MySQL."
        ),
        49: (
            "The presentation layer focuses on usability, responsive design, and role-specific dashboards so "
            "that students, teachers, registrars, and administrators can work efficiently from the browser."
        ),
        50: (
            "The backend uses PHP to handle authentication, session management, validation, business logic, "
            "and API responses, while MySQL stores secure and structured institutional data."
        ),
        51: (
            f'With these technologies, the "{PROJECT_TITLE}" provides a practical solution for registration, '
            "approval, study load assignment, schedule management, grade handling, announcements, feedback, "
            "and audit tracking."
        ),
        52: "OBJECTIVE",
        53: (
            f'The motive of the project entitled "{PROJECT_TITLE}" is to maintain institutional records and '
            "academic activities in a centralized, secure, and user-friendly system."
        ),
        54: "The objectives of this system:",
        55: "Maintain student registration, approval, and profile information.",
        56: "Maintain teacher, registrar, and administrator account details.",
        57: "Provide secure login and role-based access control for all users.",
        58: "Manage study loads, schedules, grades, announcements, and notifications.",
        59: "Maintain organized records through a structured relational database.",
        60: "Generate useful dashboards and reports for academic administration.",
        61: "PROJECT CATEGORY WEB APPLICATION",
        62: (
            "PHP is used as the primary server-side programming language because it is widely supported, "
            "simple to deploy on XAMPP/LAMP environments, and suitable for database-driven web applications."
        ),
        63: (
            "MySQL is used as the database platform because it provides structured storage, relational integrity, "
            "security features, and dependable query processing for multi-user academic data."
        ),
        64: "ADVANTAGES OF THE SELECTED TECHNOLOGY",
        65: "PHP is simple and practical for rapid server-side web development and maintenance.",
        66: "The application follows a modular structure with separate pages and APIs for each user role.",
        67: "MySQL provides reliable storage for users, grades, schedules, announcements, and logs.",
        68: "HTML, CSS, and JavaScript provide an interactive, responsive, and modern user interface.",
        69: "The project is platform-independent from the user perspective because it runs through a browser.",
        70: "Prepared statements and password hashing improve the security of the application.",
        71: "Role-based dashboards reduce complexity by exposing only relevant information to each user.",
        72: "The system can be extended with new modules such as attendance, library, or fee management.",
        73: "TOOLS/PLATFORM REQUIRED",
        74: "Operating System",
        75: "Windows 10/11 or any system capable of running Apache, PHP, and MySQL.",
        76: "HARDWARE & SOFTWARE REQUIREMENTS",
        77: "Hardware Requirements:",
        78: "Intel/AMD processor or equivalent modern CPU.",
        79: "Minimum 4 GB RAM.",
        80: "At least 1 GB free disk space for project files and database.",
        81: "Software Requirements:",
        82: "XAMPP/WAMP/LAMP stack with Apache, PHP 7.4+, and MySQL 5.7+.",
        83: "Any modern web browser such as Chrome, Edge, Firefox, or Safari.",
        84: "Code editor such as VS Code, Notepad++, or similar.",
        85: "phpMyAdmin or MySQL client for database import and administration.",
        86: "PROBLEM DEFINITION",
        87: (
            "Manual handling of admissions, schedules, grades, announcements, and student records consumes time, "
            "creates redundancy, and increases the risk of errors. The proposed system addresses these issues "
            "through centralized digital management."
        ),
        88: "REQUIREMENT SPECIFICATIONS",
        89: (
            "A Software Requirements Specification describes the expected behavior of the system, the users who "
            "interact with it, the data it manages, and the constraints under which it operates."
        ),
        90: "The general requirements of the project are:",
        91: "To maintain the admission and registration details of students.",
        92: "To keep track of students, teachers, registrars, and administrators.",
        93: "To record user account details, access roles, and approval status.",
        94: "To keep the record of grades, schedules, subjects, announcements, and feedback.",
        95: "To preserve institutional data safely with proper authentication and logging.",
        96: "PROJECT PLANNING & SCHEDULING",
        97: (
            "Project planning was carried out by identifying the core modules, arranging development activities, "
            "and assigning time to analysis, design, implementation, testing, and documentation."
        ),
        98: (
            "The work was divided into manageable stages including database design, frontend layout, backend APIs, "
            "role-based dashboards, data validation, and final report preparation."
        ),
        99: (
            "This scheduling approach helped in tracking progress and ensuring that each milestone could be tested "
            "before moving to the next stage."
        ),
        100: "GANTT CHART",
        101: (
            "A Gantt chart can be used to visualize the major phases of the project, including requirement analysis, "
            "UI design, database creation, module development, testing, and report writing."
        ),
        102: (
            "For this project, the activities were organized in a sequence that allowed the database and login system "
            "to be completed before the role-based dashboards and reporting features."
        ),
        103: "YEAR 2026",
        104: "Requirement Analysis",
        105: "Interface Design",
        106: "Database Design",
        107: "Authentication Module",
        108: "Student Module",
        109: "Registrar Module",
        110: "Teacher Module",
        111: "Admin Module",
        112: "Testing and Debugging",
        113: "Documentation",
        114: "Final Submission",
        115: "PERT CHART",
        116: (
            "PERT is useful for identifying task dependencies and estimating realistic completion flow in software "
            "projects that involve multiple modules."
        ),
        117: (
            "In this project, dependencies existed between database schema creation, backend API implementation, "
            "role-based pages, and final testing."
        ),
        118: (
            "The technique helps identify the critical path so that delays in important modules such as login, "
            "registration, or data retrieval APIs can be managed early."
        ),
        119: "Analysis completed before database implementation.",
        120: "Database finalized before module integration.",
        121: "Dashboards connected after backend API testing.",
        122: "Final validation completed before documentation.",
        123: "Critical tasks included authentication, study load handling, grades, and reporting.",
        124: "SYSTEM ANALYSIS",
        125: "IDENTIFICATION OF NEED",
        126: (
            "The system was developed after identifying the need for a centralized solution capable of handling "
            "multiple school functions through a single application."
        ),
        127: (
            "Requirement engineering was applied to understand the users, workflows, inputs, outputs, and security "
            "concerns of the proposed system."
        ),
        128: (
            "The analysis covered requirement elicitation, requirement specification, system modeling, validation, "
            "and feasibility assessment."
        ),
        129: (
            "In software engineering, requirement analysis forms the bridge between the problem domain and the "
            "design of a workable technical solution."
        ),
        130: (
            "For this project, analysis refined the roles, data entities, access privileges, and expected outputs "
            "for each type of institutional user."
        ),
        131: (
            "Meetings, observation of common academic workflows, and study of dashboard requirements were treated "
            "as the main sources of information during the initial phase."
        ),
        132: (
            "Special attention was given to common operational pain points such as pending registrations, scattered "
            "records, manual subject assignment, and delayed communication."
        ),
        133: (
            "Context-free questions were used to understand who will use the system, what data is required, and "
            "how success should be measured."
        ),
        134: (
            "The first round of analysis focused on the institution, the academic office, and the operational "
            "benefits expected from digitization."
        ),
        135: "Who initiates registration and who approves it in the institution?",
        136: "What academic and administrative benefits are expected from a centralized system?",
        137: "Which user roles need direct access to schedules, grades, and announcements?",
        138: "What type of output should the dashboards and reports produce?",
        139: "Which records must remain editable and which must be protected?",
        140: "What exact problems are caused by manual or fragmented record management?",
        141: "In what environment will the application be deployed and maintained?",
        142: "What performance, reliability, and usability constraints affect the final design?",
        143: "The final set of questions focused on verification of requirements and assumptions.",
        144: "Are the requirements complete and officially acceptable to the stakeholders?",
        145: "Are the defined roles, reports, and workflows sufficient for first deployment?",
        146: "Are the proposed interfaces practical for students, teachers, registrars, and admins?",
        147: "Can any further information improve the completeness of the system model?",
        148: (
            "Based on these concepts, the proposed solution was designed as a browser-based school management "
            "application with centralized data and role-based access."
        ),
        149: "Preliminary Investigation:",
        150: (
            "The preliminary investigation aimed to evaluate the feasibility of the project and determine whether "
            "the identified academic workflows could be implemented effectively in software."
        ),
        151: (
            "For the School Management System, the investigation clarified the project request, identified the "
            "major modules, and estimated the scale of the application."
        ),
        152: "Clarify and understand the project request and user expectations.",
        153: "Assess the benefits of digital record management over manual processes.",
        154: "Determine the technical and operational feasibility of the proposed system.",
        155: "Report the findings and use them to shape the accepted software scope.",
        156: (
            "The collected information from project documents and module requirements became the base for database "
            "design, page structure, and backend API development."
        ),
        157: "Conducting interviews and workflow observation was a practical part of analysis.",
        158: "FEASIBILITY STUDY",
        160: "Technical feasibility.",
        161: "Operational feasibility.",
        162: "Economic feasibility.",
        163: "Social feasibility.",
        164: "Management feasibility.",
        165: "Legal feasibility.",
        166: "Time feasibility.",
        167: (
            "A feasibility study is conducted to evaluate whether the proposed system can and should be developed "
            "within the available resources and constraints."
        ),
        168: (
            "The selected solution must satisfy performance requirements, reduce complexity, and remain manageable "
            "for future improvement."
        ),
        169: (
            "The School Management System was found feasible because it uses common web technologies, clear modules, "
            "and a deployment model suitable for academic environments."
        ),
        170: "TECHNICAL FEASIBILITY:",
        171: (
            "The project is technically feasible because it uses standard web technologies already supported in local "
            "development environments such as XAMPP with Apache, PHP, and MySQL."
        ),
        172: (
            "The required hardware and software are modest, and the application structure is straightforward enough "
            "to be maintained by students or academic technical staff."
        ),
        173: (
            "The selected configuration satisfies the needs of login handling, database access, dashboard rendering, "
            "and report generation."
        ),
        174: "ECONOMICAL FEASIBILITY:",
        175: (
            "Economic analysis compares the expected benefits of the proposed software with the cost of development, "
            "deployment, and maintenance."
        ),
        176: (
            "Because the project uses open and commonly available tools such as PHP, MySQL, and browser-based pages, "
            "the overall development and operating cost remains low."
        ),
        177: (
            "The institution benefits through reduced paperwork, faster approval cycles, easier communication, and "
            "better record visibility."
        ),
        178: (
            "There is no need for expensive specialized hardware, and ordinary lab systems can run the software "
            "without difficulty."
        ),
        179: "Maintenance is also economical because the codebase is modular and understandable.",
        180: "OPERATIONAL FEASIBILITY:",
        181: (
            "The project is operationally feasible because it is user-friendly and divides functions according to role, "
            "which makes day-to-day usage simpler."
        ),
        182: (
            "Students can register and check academic information, teachers can manage classes and grades, registrars "
            "can approve and organize loads, and admins can monitor the system."
        ),
        183: (
            "The use of secure login credentials and session-based access ensures that only authorized users can "
            "perform protected actions."
        ),
        184: (
            "The dashboards present relevant information clearly, helping users work with minimal training and reduced "
            "manual dependence."
        ),
        185: "In nutshell, the system has the following operational features:",
        186: "It is user-friendly.",
        187: "It reduces paperwork and repetition.",
        188: "It improves accuracy and traceability.",
        189: "It provides structured queries and data retrieval.",
        190: "It can generate reports and operational summaries.",
        191: "It is protected through login credentials and role-based access.",
        192: "ANALYSIS",
        193: (
            "System analysis in this project focused on understanding the data flow between users, backend services, "
            "and the database so that each module could be developed with clear responsibilities."
        ),
        194: "DFD",
        195: (
            "The Data Flow Diagram is useful for showing how information moves between users, forms, APIs, and the "
            "database. It simplifies the understanding of functional requirements."
        ),
        196: "DFD 1: STUDENT REGISTRATION AND APPROVAL FLOW",
        197: "Student -> Registration Form -> PHP Validation -> Users Table -> Registrar Notification",
        198: "Registrar -> Review Application -> Approve/Reject -> Status Update -> Student Access",
        199: "DFD 2: STUDY LOAD AND SCHEDULE MANAGEMENT",
        200: "Registrar -> Subject Assignment -> Study Loads Table -> Schedule Table -> Student Dashboard",
        201: "Teacher -> Schedule View -> Assigned Classes -> Grades Submission",
        202: "DFD 3: GRADE AND REPORT MANAGEMENT",
        203: "Teacher -> Grade Entry -> Grades Table -> Student Grade View -> Registrar/Admin Reports",
        204: "Admin -> Audit Logs / Announcements / Settings -> System-wide Updates",
        205: "All modules exchange validated data through role-specific APIs and MySQL tables.",
        206: "MODULE DESCRIPTION",
        207: "These are the following modules in the project:",
        208: (
            "STUDENT :- This module handles self-registration, dashboard access, study load viewing, schedule viewing, "
            "grade checking, and notifications."
        ),
        209: (
            "TEACHER :- This module allows faculty members to view schedules, assigned classes, and submit or manage grades."
        ),
        210: (
            "REGISTRAR :- This module manages applications, approval or rejection, subject assignment, schedules, feedback, "
            "grades, and reports."
        ),
        211: (
            "ADMIN :- This module controls users, buildings, departments, announcements, settings, and audit logs."
        ),
        212: (
            "AUTHENTICATION & SECURITY :- This module handles session control, password verification, role enforcement, "
            "notifications, and activity logging."
        ),
        213: (
            "REPORTING :- This module provides dashboard statistics, enrollment reporting, grade reporting, and activity visibility."
        ),
        214: "DATA STRUCTURE SNAP SHOT",
        215: (
            "DATA DICTIONARY :- The data dictionary stores the description of data items and structures used in the database. "
            "The main entities of the project are listed below."
        ),
        216: "Users (students, teachers, registrars, admins)",
        217: "Subjects and Study Loads",
        218: "Schedules and Grades",
        219: "Buildings and Rooms",
        220: "Announcements, Notifications, and Feedback",
        221: "Audit Logs and System Settings",
        222: "LIST OF REPORTS",
        223: "The following reports and summaries are generated or supported:",
        224: "Enrollment and application reports for registrar monitoring.",
        225: "Grade reports, dashboard statistics, and activity summaries for administration.",
        226: "SCOPE AND FUTURE ENHANCEMENT",
        227: (
            "There is always scope for improvement in any software system. The present project already covers the essential "
            "needs of academic record and user management, but it can be expanded further."
        ),
        228: "The main future scope is as follows:",
        229: "To support a larger volume of institutional data and multi-campus management.",
        230: "To reduce manual effort further through automation and smart notifications.",
        231: "To improve integration with attendance, payment, and document modules.",
        232: "To provide more advanced analytics and communication tools.",
        233: "IMPLEMENTATION METHODOLOGY",
        234: (
            "Implementation was carried out by first preparing the database schema, then building the authentication layer, "
            "followed by the frontend pages and role-specific API endpoints."
        ),
        235: (
            "The software is designed to run on an intranet or internet-connected web server with PHP and MySQL support."
        ),
        236: (
            "XAMPP-based deployment was chosen during development because it provides Apache, PHP, and MySQL in one "
            "environment and is convenient for testing."
        ),
        237: (
            "Create separate user roles for this application: student, teacher, registrar, and admin so that responsibilities "
            "and permissions remain clearly separated."
        ),
        238: (
            "Create required tables: users, subjects, study_loads, schedules, grades, buildings, rooms, departments, "
            "announcements, notifications, feedback, audit_logs, and system_settings."
        ),
        239: "Create a complete deployable set of files including frontend pages, PHP handlers, APIs, and SQL schema.",
        240: "TESTING",
        241: "Software testing consists of the following stages.",
        242: "TEST PLAN DEVELOPMENT:",
        243: (
            "Testing was planned to verify authentication, validations, role-based redirection, data retrieval, data entry, "
            "and overall integration between modules."
        ),
        244: "TESTING STRATEGY:",
        245: (
            "The testing strategy included module-wise verification, database-backed functional checks, error handling, and "
            "cross-role behavior validation with both valid and invalid inputs."
        ),
        246: "UNIT TESTING:",
        247: (
            "Unit testing focused on individual scripts such as login, registration, dashboard data APIs, and record-saving "
            "operations to ensure that each module worked independently."
        ),
        248: (
            "Validation checks were applied for empty inputs, duplicate entries, invalid credentials, and protected actions."
        ),
        249: (
            'For example, incorrect login credentials return an error message, while pending student accounts are blocked '
            "until registrar approval."
        ),
        250: "INTEGRATION TESTING:",
        251: (
            "Integration testing verified that frontend forms, PHP APIs, session handling, and database tables worked together "
            "correctly across the complete application."
        ),
        252: "VALIDATION TESTING:",
        253: (
            "Validation testing checked whether the implemented system matched the intended requirements of school administration, "
            "student services, and academic record handling."
        ),
        254: "TEST CASE DESIGN",
        255: "The techniques used in deriving test cases are explained below.",
        256: "CONDITION TESTING:",
        257: (
            "Condition testing verified decision logic such as role checks, account status checks, required field validation, "
            "and successful/failed API responses."
        ),
        258: "BOUNDARY VALUE ANALYSIS:",
        259: (
            "Boundary value analysis was applied to input lengths, status transitions, and selected field constraints such as "
            "minimum password length and required values."
        ),
        260: "EQUIVALENCE PARTITIONING:",
        261: (
            "Equivalence partitioning grouped inputs into valid and invalid classes such as registered/unregistered email, "
            "approved/pending student account, or authorized/unauthorized role."
        ),
        262: (
            "This reduced the number of cases needed while still covering the most important behaviors of the system."
        ),
        263: "LIMITATIONS AND FURTHER ENHANCEMENTS",
        264: "LIMITATIONS:",
        265: (
            "Although the project is functional and modular, some institutional requirements may still need additional refinement "
            "for production-scale deployment."
        ),
        266: "No dedicated attendance module is included in the current version.",
        267: "Online payment and document verification workflows are not fully implemented.",
        268: "Advanced analytics, notifications, and backup management can be improved further.",
        269: "RECOMMENDED AREAS FOR FURTHER RESEARCH",
        270: (
            "Considering future academic and administrative demands, the following areas can be explored for strengthening the system."
        ),
        271: "Automatic attendance, timetable conflict detection, and faculty workload planning can be added.",
        272: "Digital document submission, approval workflow, and student communication can be expanded.",
        273: "Research can also focus on predictive reports, AI assistance, and stronger analytics dashboards.",
        274: "Institution-wide standards for backup, audit review, and secure data exchange can be formalized.",
        275: "SECURITY MECHANISM",
        276: (
            "Security is an essential concern in any software system that handles user accounts and institutional records. "
            "This project implements multiple safeguards suitable for an academic web application."
        ),
        277: (
            "Passwords are stored using hashing, login access is role-based, and students with pending or rejected status "
            "cannot access protected areas."
        ),
        278: (
            "Audit logs record important actions, and notifications allow relevant users to be informed when new events occur."
        ),
        279: (
            "Prepared statements are used in backend operations to reduce SQL injection risk, while session variables manage "
            "authenticated state."
        ),
        280: (
            "Administrative control is restricted to authorized users, and each role sees only the modules needed for its duties."
        ),
        281: "SNAPSHOTS",
        2129: "BIBLIOGRAPHY",
        2130: "Software Engineering, by Roger S. Pressman.",
        2131: "PHP and MySQL Web Development, by Luke Welling and Laura Thomson.",
        2132: "Learning Web Design and Modern Front-End Development references.",
        2133: "MySQL documentation, PHP documentation, and HTML/CSS/JavaScript references.",
        2134: "REFERENCES",
    }

    for index, paragraph in non_empty_body_paragraphs(body):
        if index in body_map:
            set_paragraph_text(paragraph, body_map[index])


def fill_appendix(body) -> None:
    appendix_start = 282
    bibliography_start = 2129

    code_files = [
        ROOT / "login.html",
        ROOT / "register.html",
        ROOT / "php" / "config.php",
        ROOT / "php" / "login.php",
        ROOT / "php" / "register.php",
        ROOT / "php" / "database.sql",
        ROOT / "css" / "style.css",
        ROOT / "admin" / "dashboard.php",
        ROOT / "registrar" / "dashboard.php",
        ROOT / "student" / "dashboard.php",
        ROOT / "teacher" / "dashboard.php",
        ROOT / "registrar" / "manage_loads.php",
        ROOT / "registrar" / "reports.php",
        ROOT / "admin" / "users.php",
        ROOT / "php" / "api" / "student" / "get_dashboard_data.php",
        ROOT / "php" / "api" / "teacher" / "get_dashboard_data.php",
        ROOT / "php" / "api" / "registrar" / "get_dashboard_data.php",
        ROOT / "php" / "api" / "admin" / "get_dashboard_data.php",
    ]

    appendix_lines = []
    for path in code_files:
        if not path.exists():
            continue
        appendix_lines.append(f"{path.name.upper()} ({path.relative_to(ROOT)})")
        appendix_lines.append("Code:")
        with path.open("r", encoding="utf-8", errors="ignore") as handle:
            for raw_line in handle:
                line = raw_line.rstrip("\n\r")
                appendix_lines.append(line if line.strip() else " ")

    cursor = 0
    for index, paragraph in non_empty_body_paragraphs(body):
        if index < appendix_start or index >= bibliography_start:
            continue
        if cursor < len(appendix_lines):
            set_paragraph_text(paragraph, appendix_lines[cursor])
            cursor += 1
        else:
            set_paragraph_text(paragraph, " ")


def rebuild_docx(tmp_dir: Path) -> None:
    output_path = OUTPUT
    if output_path.exists():
        try:
            output_path.unlink()
        except PermissionError:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = ROOT / f"School_Management_System_Project_Report_{stamp}.docx"

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as target_zip:
        for file_path in tmp_dir.rglob("*"):
            if file_path.is_file():
                arcname = file_path.relative_to(tmp_dir).as_posix()
                target_zip.write(file_path, arcname)

    return output_path


def main() -> None:
    if not TEMPLATE.exists():
        raise FileNotFoundError(f"Template not found: {TEMPLATE}")

    temp_dir = ROOT / "_report_build"
    if temp_dir.exists():
        shutil.rmtree(temp_dir, ignore_errors=True)
    temp_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(TEMPLATE, "r") as source_zip:
        source_zip.extractall(temp_dir)

    document_xml = temp_dir / "word" / "document.xml"
    tree = ET.parse(document_xml)
    root = tree.getroot()
    body = root.find("w:body", NS)
    if body is None:
        raise RuntimeError("Unable to locate document body in template.")

    replace_in_all_text_nodes(root)
    update_front_tables(root)
    apply_body_map(body)
    fill_appendix(body)

    tree.write(document_xml, encoding="utf-8", xml_declaration=True)
    output_path = rebuild_docx(temp_dir)
    shutil.rmtree(temp_dir, ignore_errors=True)
    print(f"Created report: {output_path}")


if __name__ == "__main__":
    main()
