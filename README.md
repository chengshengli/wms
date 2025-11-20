# Amazon Overseas Warehouse Management System (WMS)

This is a Minimum Viable Product (MVP) for a Warehouse Management System designed for Amazon sellers using overseas warehousing.

## System Architecture

The system is built using a modern web stack:

- **Backend**: Python (FastAPI)
  - Fast, async API framework.
  - SQLAlchemy for ORM.
  - Pydantic for data validation.
- **Frontend**: React + Vite
  - Modern frontend tooling.
  - Tailwind CSS for styling.
- **Database**: SQLite (can be easily swapped for PostgreSQL).

## Features

1.  **Product Management**: Manage SKUs, dimensions, and weight.
2.  **Inventory Management**: Track stock levels at various locations.
3.  **Inbound Operations**: Create and process receiving orders (from suppliers).
4.  **Outbound Operations**: Process shipping orders (to Amazon FBA or direct to customer).
5.  **Amazon Integration**: (Mocked) Architecture ready for Amazon SP-API integration.

## Directory Structure

- `/backend`: The FastAPI application.
- `/frontend`: The React application.

## Getting Started

(Instructions will be added as the project is built)
