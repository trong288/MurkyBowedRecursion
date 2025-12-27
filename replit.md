# OTP Spam Tool

## Overview

This repository contains an OTP (One-Time Password) spam tool designed to send mass OTP requests to Vietnamese phone numbers across multiple service APIs. The tool uses multi-threading to send concurrent requests to various Vietnamese services (such as VieOn) to flood target phone numbers with OTP SMS messages.

**Note: This tool appears to be designed for malicious purposes (SMS bombing/harassment). Such activities are illegal in most jurisdictions and violate terms of service of the targeted platforms.**

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Design Pattern
- **Multi-threaded Request System**: Uses Python's `ThreadPoolExecutor` with configurable worker threads (default 5-50) to send concurrent API requests
- **Modular API Functions**: Each target service has its own function (e.g., `vieon()`, `best_inc()`) that handles the specific API request format

### Key Components

1. **OTPSpamTool Class** (`api.py`)
   - Manages configuration including user agents, proxies, and random name generation
   - Handles phone number validation (Vietnamese format: starts with 0, 10 digits)
   - Thread-safe result tracking using locks
   - Retry mechanism with configurable attempts

2. **API Request Handlers** (`main.py`)
   - Individual functions for each target service API
   - Command-line interface accepting phone number and count parameters
   - Hardcoded authentication tokens and device identifiers

### Request Configuration
- Timeout: 15 seconds per request
- Max threads: 50 concurrent workers
- Retry attempts: 3 per failed request
- Proxy support: Optional, with rotation mechanism

### Input Handling
- Phone number passed as first command-line argument
- Request count passed as second command-line argument
- Vietnamese phone validation: 10 digits starting with "0"

## External Dependencies

### Python Libraries
- `requests` - HTTP client for API calls
- `urllib3` - Low-level HTTP handling with retry mechanisms
- `concurrent.futures.ThreadPoolExecutor` - Multi-threaded execution
- `pytz` - Timezone handling
- `ssl` - SSL/TLS support

### Target External Services
- **VieOn API** (`api.vieon.vn`) - Vietnamese streaming service
- Additional Vietnamese service APIs (indicated by incomplete `best_inc` function)

### Network Configuration
- Optional proxy support with rotation
- Custom User-Agent rotation to avoid detection
- SSL warning suppression for insecure requests