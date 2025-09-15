# Package Sorter

## Overview

This is a Python-based package sorting system that classifies packages into three categories (STANDARD, SPECIAL, or REJECTED) based on their physical dimensions and mass. The system applies business rules to determine appropriate handling stacks for packages in what appears to be a logistics or shipping environment.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Algorithm Design
The sorting logic follows a rule-based classification system:
- **REJECTED**: Packages that are both bulky AND heavy
- **SPECIAL**: Packages that are either bulky OR heavy (but not both)
- **STANDARD**: Packages that are neither bulky nor heavy

### Classification Criteria
- **Bulky Definition**: Volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm
- **Heavy Definition**: Mass ≥ 20 kg

### Code Organization
- Single-file architecture with focused functionality
- Pure function design - no side effects or external dependencies
- Built-in test suite for validation
- Clear separation between core logic and testing

### Design Patterns
- **Single Responsibility**: Each function has one clear purpose
- **Functional Programming**: Stateless functions with predictable outputs
- **Test-Driven Approach**: Comprehensive test cases included in the module

## External Dependencies

This is a standalone Python application with no external dependencies:
- Uses only Python standard library
- No database connections
- No API integrations
- No third-party packages required
- Self-contained testing framework