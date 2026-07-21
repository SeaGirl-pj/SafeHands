# SafeHands

SafeHands is a Python-based desktop accounting and inventory management system developed for an addiction treatment clinic.

The application helps administrators and personnel manage daily financial records, medicine inventory, patient debts, discounts, medicine prices, and financial reports through a Persian-language interface.

---

## Features

### Financial Management

- Record daily income and medicine sales
- Separate cash and card payments
- Calculate total daily income
- View financial records by date and personnel
- Edit and delete authorized records
- Lock approved financial records
- Unlock records when corrections are required

### Inventory Management

- Track medicine quantities
- Manage inventory across different storage locations
- Record medicine deliveries and inventory transfers
- View the current stock of each medicine
- Manage medicine prices

### Debt and Discount Management

- Register patient debts
- Add, edit, and delete debt records
- Manage clinic discounts
- Track financial adjustments

### Reports and Data Visualization

- Generate monthly and yearly financial reports
- Display income and sales data through charts
- Compare financial performance across different periods
- Save generated charts

### User Access

SafeHands includes two separate user panels.

#### Admin Panel

Administrators have access to:

- Financial records
- Income and sales reports
- Medicine inventory
- Inventory deliveries
- Patient debts
- Discounts
- Medicine prices
- User management
- Financial record approval and locking

#### Personnel Panel

Personnel have restricted access to daily operational tasks, including:

- Registering medicine sales
- Recording payments
- Viewing available medicine inventory
- Managing permitted daily records

---

## Technologies

- Python
- SQLite
- Desktop GUI
- Matplotlib
- Persian date support
- Object-Oriented Programming
- Layered application architecture

---

## Project Structure

```text
SafeHands/
├── .internal/       # Internal application files
├── bl/              # Business Logic Layer
├── dal/             # Data Access Layer
├── database/        # SQLite databases
├── ui/              # User interface modules
├── SafeHands.exe    # Windows executable file
└── README.md
```

The project follows a layered structure to separate the user interface, business logic, and database operations.

---

## How to Run

### Windows

1. Download or clone the repository.
2. Open the project folder.
3. Run:

```text
SafeHands.exe
```

The application is currently designed for Windows.

---

## Screenshots

### Financial Analytics

The financial dashboard allows administrators to review monthly and yearly income trends.

### Daily Financial Records

Administrators can review cash payments, card transactions, total income, responsible personnel, and transaction dates.

### Financial Record Approval

Approved records can be locked to prevent unauthorized modifications and unlocked when corrections are required.

### Medicine Inventory

The inventory section displays medicine quantities across different storage locations.

### Inventory Delivery

Administrators can record medicine deliveries and transfers between storage locations.

### Medicine Price Management

Medicine prices can be viewed and updated through the administration panel.

---

## Privacy and Security

SafeHands was developed for use in a healthcare environment. Patient and financial information must be handled carefully.

Before publishing or sharing the project:

- Do not upload real patient names
- Do not upload medical or financial records
- Do not publish production database files
- Remove usernames and passwords
- Use fictional information in screenshots
- Store passwords securely
- Restrict access based on user roles

> This repository should only contain anonymized or fictional demonstration data.

---

## What I Learned

Developing SafeHands improved my skills in:

- Python desktop application development
- SQLite database design
- Role-based access control
- Financial data processing
- Inventory management systems
- Data visualization
- Persian user-interface development
- Layered software architecture
- Turning real business requirements into practical software

---

## Future Improvements

Planned improvements include:

- Secure password hashing
- Automated database backups
- Audit logs for financial changes
- Exporting reports to Excel and PDF
- Advanced search and filtering
- Low-stock notifications
- Improved user-interface design
- Automated tests
- English-language support
- Installation package for Windows

---

## Project Status

SafeHands is functional and continues to be improved.

---

## Author

Developed by **Sepideh Estiri**

- GitHub: [SeaGirl-pj](https://github.com/SeaGirl-pj)
- LinkedIn:[SepidehS3](https://www.linkedin.com/in/sepideh-estiri-a08201317/?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BcR0DXqWsRFGCCNeOhNrZmw%3D%3D)

---

## Disclaimer

SafeHands is an independent software project developed to simplify accounting, inventory tracking, and administrative reporting for a clinic.

It should not be considered production-ready for storing sensitive healthcare information without a complete security, privacy, and legal review.
