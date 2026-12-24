# Bhoj OS

**Order dekhi hisab samma, sabai Bhoj OS ma.**

Bhoj OS is a cloud-based restaurant management system designed to simplify daily restaurant operations. It aims to bring order management, kitchen operations, table management, billing, and payments together in one platform.

Built with the needs of restaurants in Nepal in mind, Bhoj OS is being developed with a focus on simplicity, reliability, and practical day-to-day use.

> **Project status:** Early development — MVP in progress.

## About the Project

Managing restaurant operations across different tools and manual processes can be difficult. Bhoj OS aims to provide a centralized platform where restaurant owners and staff can manage their daily operations efficiently.

The initial version is being developed and validated with a small restaurant operation before expanding its functionality.

## Planned Features

- **Workspace Management** — Separate restaurant workspaces and staff memberships.
- **Staff & Roles** — Role-based access for owners, managers, waiters, cashiers, kitchen staff, and delivery staff.
- **Menu Management** — Manage categories, menu items, prices, and variants.
- **Table Management** — Manage restaurant tables and active orders.
- **Order Management** — Handle dine-in, takeaway, and delivery orders.
- **Kitchen Display System** — Track submitted orders and item preparation status.
- **Billing & Payments** — Generate bills, record payments, and track outstanding balances.
- **Daily Dashboard** — View essential daily restaurant sales and operational information.

*These are planned MVP capabilities; implementation is ongoing.*

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js, TypeScript |
| Styling | Tailwind CSS, shadcn/ui |
| Backend | Python, Django, Django REST Framework |
| Database | PostgreSQL |
| Authentication | Custom Django User Model, email-based authentication |
| Architecture | Modular Monolith, Multi-tenant SaaS |

Additional technologies may be introduced as the project evolves.

## Project Architecture

Bhoj OS follows a modular monolithic architecture. Each major business domain is organized into a separate Django application.

Initial backend modules:

- `accounts` — User authentication and account management
- `workspaces` — Restaurant workspaces and memberships
- `menu` — Menu categories and items
- `tables` — Restaurant table management
- `orders` — Order creation and lifecycle
- `kitchen` — Kitchen order processing
- `billing` — Bill generation and corrections
- `payments` — Payment records
- `reports` — Operational reports and dashboard data

## Development Setup

### Prerequisites

- Python 3.12+
- Node.js (for the frontend)
- PostgreSQL
- Git

### Backend Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/BhojOS.git
cd BhojOS/backend
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the backend directory:

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=bhojos
DB_USER=bhojos_user
DB_PASSWORD=your-database-password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Run database migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

The backend development server will be available at:

`http://127.0.0.1:8000/`

### Frontend Setup

Frontend setup instructions will be added when the frontend application is initialized.

## Project Roadmap

- [x] Initial Django backend setup
- [x] PostgreSQL database connection
- [x] Custom email-based User model
- [x] Initial database migration
- [ ] Workspace and membership management
- [ ] Restaurant settings and staff permissions
- [ ] Menu management
- [ ] Table management
- [ ] Order management
- [ ] Kitchen Display System
- [ ] Billing and payment management
- [ ] Frontend integration
- [ ] MVP testing with a real restaurant operation

## Project Goals

1. Build a practical restaurant management solution.
2. Validate the MVP through real restaurant operations.
3. Keep the system maintainable and easy to extend.
4. Develop a reliable foundation for a multi-tenant SaaS product.

## Contributing

Bhoj OS is currently under active development. Contribution guidelines will be added as the project matures.

## License

The license will be specified when the project licensing decision is finalized.

---

**Bhoj OS — The complete restaurant operating system.**