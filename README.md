# 🕌 e-Khairat Management System

A comprehensive web-based management system for Islamic charity and welfare organizations (Khairat), built with Django. This platform streamlines member registration, payment processing, death benefit claims, and organizational management through a role-based access control system.

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [User Roles](#user-roles)
- [System Architecture](#system-architecture)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Database Models](#database-models)
- [Development Phases](#development-phases)
- [Future Enhancements](#future-enhancements)
- [License](#license)

## 🎯 Overview

e-Khairat is a digital transformation solution for traditional Islamic charity organizations (Khairat/Takaful). These organizations provide death benefits and financial assistance to members' families during times of loss. This system modernizes the entire operational workflow, from member registration to death claim processing.

**Development Context:** Programming for Data & Interactive Environment (PDIE)  
**Development Duration:** 3 Phases (Planning, Implementation, Testing)  
**Target Users:** Khairat organizations, mosques, and Islamic community associations

### What is Khairat?
Khairat is an Islamic mutual aid society where members contribute regular fees. When a member or their dependent passes away, the bereaved family receives financial assistance from the collective fund. This system helps manage such organizations efficiently.

## ✨ Features

### 👥 User Management
- **Multi-Role Authentication System**
  - Chairman (Pengerusi) - Administrative access
  - Committee Members (AJK) - Operational management
  - Members (Ahli) - Self-service portal
- Secure login/logout functionality
- Role-based dashboard access
- User profile management

### 📝 Member Registration & Management
- **New Member Registration**
  - Personal information collection
  - IC/Passport validation
  - Address and contact details
  - Emergency contact information
- **Profile Management**
  - Update personal information
  - Change contact details
  - View membership status
- **Dependent Management**
  - Register family members (spouse, children, parents)
  - Update dependent information
  - Track dependent eligibility
  - Manage dependent benefits

### 💰 Payment System
- **Registration Fee Processing**
  - One-time registration payment
  - Payment verification and tracking
- **Annual Fee Management**
  - Recurring yearly contributions
  - Payment history tracking
  - Outstanding payment alerts
  - Receipt generation
- **Payment Status Dashboard**
  - View paid/pending amounts
  - Payment deadline notifications
  - Transaction history

### ⚰️ Death Reporting & Claims Management
- **Death Report Submission**
  - Member death registration
  - Dependent death registration
  - Upload supporting documents (death certificate)
  - Automatic benefit calculation
- **Claims Processing**
  - Chairman/AJK review and approval workflow
  - Benefit disbursement tracking
  - Claim status updates
- **Death Benefit Management**
  - Predefined benefit amounts based on membership type
  - Dependent-specific benefit rules
  - Claim history and records

### 📊 Administrative Functions
- **Chairman Dashboard**
  - Complete system overview
  - Member statistics and analytics
  - Financial reports
  - Death claim approvals
  - System-wide management
- **AJK (Committee) Dashboard**
  - Member management assistance
  - Payment verification
  - Death report processing
  - Report generation

### 📈 Reporting & Analytics
- Member statistics (active/inactive)
- Payment collection reports
- Death benefit disbursement tracking
- Financial summaries

## 👥 User Roles

### 1. Chairman (Pengerusi) 🏛️
**Highest Authority**

**Capabilities:**
- ✅ Full system access and oversight
- ✅ Approve/reject death benefit claims
- ✅ Manage committee members (AJK)
- ✅ View comprehensive financial reports
- ✅ System configuration and settings
- ✅ Override permissions for critical operations
- ✅ Generate organizational reports

### 2. AJK (Ahli Jawatankuasa) - Committee Members 👔
**Operational Management**

**Capabilities:**
- ✅ Process member registrations
- ✅ Verify payment submissions
- ✅ Handle death report documentation
- ✅ Assist with member inquiries
- ✅ Update member records (with restrictions)
- ✅ Generate operational reports
- ✅ Coordinate with Chairman for approvals

### 3. Ahli (Members) 👤
**Self-Service Portal**

**Capabilities:**
- ✅ Register as new member
- ✅ Update personal profile information
- ✅ Register and manage dependents
- ✅ Submit registration and annual fee payments
- ✅ View payment history and status
- ✅ Report member/dependent deaths
- ✅ Track claim status
- ✅ View membership benefits
- ❌ Cannot access other members' data
- ❌ Cannot approve claims

## 🏗️ System Architecture

### Application Structure
```
e-Khairat System
├── Authentication Layer
│   ├── Role-based login
│   └── Session management
├── Member Management Module
│   ├── Registration
│   ├── Profile updates
│   └── Dependent management
├── Payment Processing Module
│   ├── Registration fees
│   ├── Annual fees
│   └── Payment tracking
├── Death Management Module
│   ├── Death reporting
│   ├── Claims processing
│   └── Benefit calculation
└── Administrative Module
    ├── User management
    ├── Report generation
    └── System settings
```

### Data Flow
1. **Member Registration Flow**
   - New member submits registration → Payment processing → AJK verification → Chairman approval → Active membership

2. **Death Claim Flow**
   - Death reported by member → Documentation upload → AJK review → Chairman approval → Benefit disbursement

3. **Payment Flow**
   - Payment submission → Receipt generation → Payment verification → Record update → Member notification

## 🛠️ Technologies Used

### Backend
- **Django 4.x** - High-level Python web framework
- **Python 3.x** - Core programming language
- **SQLite** - Lightweight relational database
- **Django ORM** - Database abstraction layer
- **Django Forms** - Form handling and validation
- **Django Authentication** - User authentication system

### Frontend
- **HTML5** - Structure and content (Django Templates)
- **CSS3** - Styling and responsive design
- **JavaScript** - Client-side interactivity and validation
- **Bootstrap** (optional) - UI components and responsiveness

### Development Tools
- **Django Admin** - Built-in administration interface
- **Django Debug Toolbar** (development) - Debugging assistance
- **Git** - Version control

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/naqibhazian/e-Khairat-Management-System.git
cd e-Khairat-Management-System
```

2. **Create a virtual environment (recommended)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install Django
```

For production deployment, create `requirements.txt`:
```bash
pip freeze > requirements.txt
```

4. **Run database migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create a superuser (Chairman account)**
```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.

6. **Run the development server**
```bash
python manage.py runserver
```

7. **Access the application**
- Main site: http://127.0.0.1:8000/e-khairat/
- Admin panel: http://127.0.0.1:8000/admin/

## 🚀 Usage

### For Administrators (Chairman/AJK)

1. **Login to Admin Panel**
   - Navigate to `/admin/`
   - Use superuser or AJK credentials

2. **Manage Members**
   - View all registered members
   - Approve new registrations
   - Update member information
   - Manage member status (active/inactive)

3. **Process Payments**
   - Verify payment submissions
   - Mark payments as received
   - Generate payment reports

4. **Handle Death Claims**
   - Review death reports
   - Verify documentation
   - Approve benefit disbursement
   - Track claim history

### For Members (Ahli)

1. **Register as New Member**
   - Click "Register" on homepage
   - Fill in personal details
   - Submit required documents
   - Pay registration fee

2. **Manage Dependents**
   - Login to member portal
   - Navigate to "Dependents" section
   - Add family members (spouse, children, parents)
   - Update dependent information as needed

3. **Make Payments**
   - View payment dashboard
   - Pay registration fee (one-time)
   - Pay annual fees (yearly)
   - Download receipts

4. **Report Death**
   - Login to portal
   - Navigate to "Death Report" section
   - Select member or dependent
   - Upload death certificate
   - Submit claim
   - Track claim status

## 📁 Project Structure

```
e_khairat/
├── e_khairat/                    # Django project settings
│   ├── __init__.py
│   ├── settings.py              # Project configuration
│   ├── urls.py                  # Main URL routing
│   ├── wsgi.py                  # WSGI configuration
│   └── asgi.py                  # ASGI configuration
├── khairat_app/                 # Main application
│   ├── migrations/              # Database migrations
│   ├── static/                  # Static files (CSS, JS, images)
│   ├── templates/               # HTML templates
│   │   ├── chairman/           # Chairman-specific pages
│   │   ├── ajk/                # AJK-specific pages
│   │   ├── ahli/               # Member-specific pages
│   │   └── base.html           # Base template
│   ├── __init__.py
│   ├── admin.py                # Admin interface configuration
│   ├── apps.py                 # App configuration
│   ├── forms.py                # Django forms
│   ├── models.py               # Database models
│   ├── views.py                # View functions (31KB - core logic)
│   ├── urls.py                 # App URL routing
│   └── tests.py                # Unit tests
├── db.sqlite3                   # SQLite database (212KB)
├── manage.py                    # Django management script
├── .gitignore                   # Git ignore rules
└── README.md                    # Project documentation
```

## 🗄️ Database Models

### Key Models

**User Model (Extended)**
- Role field (Chairman/AJK/Ahli)
- Additional profile fields
- Permissions mapping

**Member Model**
- IC/Passport number (unique)
- Full name
- Date of birth
- Gender
- Address (full details)
- Contact information (phone, email)
- Emergency contact
- Membership status (active/inactive)
- Registration date
- Membership number (auto-generated)

**Dependent Model**
- Relationship to member (Foreign Key)
- Dependent type (spouse/child/parent)
- IC/Passport number
- Full name
- Date of birth
- Relationship status
- Eligibility status

**Payment Model**
- Member reference (Foreign Key)
- Payment type (registration/annual)
- Amount
- Payment date
- Payment method
- Receipt number
- Verification status
- Verified by (AJK/Chairman)

**DeathReport Model**
- Reporter (member)
- Deceased person (member or dependent)
- Date of death
- Death certificate upload
- Claim amount
- Claim status (pending/approved/rejected)
- Approved by (Chairman)
- Processing date
- Notes

> **Note:** Actual model implementation may vary. See `models.py` for detailed schema (2.8KB).

## 📋 Development Phases

### Phase 1: Planning & Analysis
**Duration:** Initial weeks  
**Deliverables:**
- System requirements analysis
- User role definition
- Database schema design
- UI/UX wireframes
- Project timeline and milestones

**Key Decisions:**
- Django framework selection
- SQLite for development
- Role-based access architecture
- Module prioritization

### Phase 2: Implementation
**Duration:** Core development period  
**Deliverables:**
- Database models implementation
- Authentication system
- Member management module
- Payment processing system
- Death reporting functionality
- Admin dashboards
- Frontend templates

**Development Approach:**
- Iterative module development
- Regular testing and debugging
- Code review and optimization
- Documentation updates

### Phase 3: Testing & Refinement
**Duration:** Final weeks  
**Deliverables:**
- Unit testing for core functions
- Integration testing
- User acceptance testing (UAT)
- Bug fixes and optimizations
- Performance improvements
- Final documentation
- Deployment preparation

**Testing Focus:**
- Role-based access control validation
- Payment processing accuracy
- Data integrity checks
- Security testing
- User experience refinement

## 🎓 Learning Outcomes

This project demonstrates proficiency in:
- ✅ Full-stack web development with Django
- ✅ MVC (Model-View-Template) architecture
- ✅ Complex database design with relationships
- ✅ Role-based authentication and authorization
- ✅ Form handling and validation
- ✅ File upload management (death certificates)
- ✅ CRUD operations across multiple models
- ✅ Business logic implementation
- ✅ Secure payment handling concepts
- ✅ User experience design for multiple personas
- ✅ Project management through structured phases

## 🚧 Future Enhancements

Potential features for future development:
- [ ] **Online Payment Integration** (Stripe, PayPal, FPX)
- [ ] **Email Notifications** for claims, payments, and updates
- [ ] **SMS Alerts** for critical notifications
- [ ] **Digital Receipt Generation** (PDF exports)
- [ ] **Advanced Reporting** with charts and analytics
- [ ] **Mobile App Version** (React Native/Flutter)
- [ ] **Document Management System** for certificates and proofs
- [ ] **Automated Payment Reminders**
- [ ] **Multi-language Support** (Malay, English, Arabic)
- [ ] **Cloud Deployment** (AWS, DigitalOcean, Heroku)
- [ ] **Backup and Recovery System**
- [ ] **Audit Trail** for all transactions
- [ ] **Dependent Auto-Expiry** based on age/status
- [ ] **Financial Forecasting** for fund management
- [ ] **Integration with National Death Registry** (JPN)

## 👨‍💻 Developer

**Naqib Hazian**  
Diploma in Computer Science

- GitHub: [@naqibhazian](https://github.com/naqibhazian)
- LinkedIn: [Naqib Hazian](https://linkedin.com/in/naqibhazian)

## 📄 License

This project is licensed under the MIT License - free to use for educational and non-commercial purposes.

## 🙏 Acknowledgments

- **Programming for Data & Interactive Environment (PDIE) Course** - Project foundation and guidance
- **Django Documentation** - Comprehensive framework reference
- **Islamic Community Organizations** - Domain knowledge and requirements
- **Testing Volunteers** - User feedback and validation

---

⭐ **If you find this project helpful, please consider giving it a star!**

*Modernizing Islamic charity management through technology* 🕌💻

## 📞 Support

For questions, issues, or suggestions:
- Open an issue on GitHub
- Contact via LinkedIn
- Email: [Available on request]

---

**Built with dedication to serve the Muslim community** 🤲