# Employee Purchase Request

A custom Odoo module that allows employees to submit purchase requests and enables authorized managers to review, approve, or reject them. Approved requests are automatically converted into Requests for Quotation (RFQs) in the Odoo Purchase module.

## Features

- **Purchase Request Management** — Create and manage employee purchase requests.
- **Request Reference** — Automatically generate unique request references using Odoo sequences.
- **Multiple Products** — Add multiple products with individual quantities and estimated prices to a single request.
- **Approval Workflow** — Submit, approve, and reject purchase requests.
- **Vendor Selection** — Select vendors from registered suppliers.
- **Purchase Integration** — Automatically create an RFQ when a request is approved.
- **RFQ Smart Button** — Open the generated RFQ directly from the purchase request.
- **Access Control** — Separate User and Manager permissions.
- **Record Rules** — Employees can only access their own requests, while managers can access all requests.
- **Data Validation** — Prevent approval when the vendor or product list is missing, or when a product quantity is not greater than zero.
- **Request Locking** — Prevent modifications after a request has been submitted.

## Workflow

The module implements the following workflow:

1. **Draft** — Employee creates a purchase request and adds products.
2. **Submitted** — Employee submits the request for approval.
3. **Approved** — Manager approves the request. The system automatically creates an RFQ in Odoo Purchase.
4. **Rejected** — Manager rejects the request.

## Technology Stack

- Python
- Odoo 19
- PostgreSQL
- XML
- Docker & Docker Compose
- Git

## Module Structure

```text
employee_purchase_request/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── purchase_request.py
│   └── purchase_request_line.py
├── security/
│   ├── ir.model.access.csv
│   └── security.xml
├── data/
│   └── sequence.xml
└── views/
    └── purchase_request_views.xml
```

## Database Models

### 1. purchase.request

The main model that stores purchase request information.

Important fields:
- `name`
- `employee_id`
- `reason`
- `state`
- `vendor_id`
- `purchase_order_id`
- `line_ids`

### 2. purchase.request.line

Stores individual products associated with a purchase request.

Important fields:
- `request_id`
- `product_id`
- `quantity`
- `estimated_price`

### Relationships

- One Purchase Request can contain multiple Purchase Request Lines.
- Each Purchase Request Line belongs to one Purchase Request.
- Each Purchase Request can generate an RFQ in Odoo Purchase.

## Security & Access Control

The module provides two access groups:

| Feature | User | Manager |
|---|---|---|
| Create purchase requests | Yes | Yes |
| View own requests | Yes | Yes |
| View all requests | No | Yes |
| Submit requests | Yes | Yes |
| Approve requests | No | Yes |
| Reject requests | No | Yes |

Security is implemented using:
- Access Control Lists (ACL).
- Record Rules.
- Group-based button visibility.
- Server-side permission checks for approval and rejection actions.
- Request validation and modification restrictions.

## Installation Guide

1. Copy the `employee_purchase_request` folder into your Odoo custom addons directory.
2. Make sure the required Odoo modules are installed:
   - Employees (`hr`)
   - Purchase (`purchase`)
3. Update the Apps List in Odoo.
4. Search for **Employee Purchase Request**.
5. Install the module.

## Screenshots

Screenshots of the module interface and workflow will be added here.
