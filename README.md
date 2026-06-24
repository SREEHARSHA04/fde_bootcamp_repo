# Order Platform Demo

This repository contains a simple multi-service demo application used to simulate
code changes, pull requests, and service failures for root cause analysis workflows.

## Services

- payment-service - handles payment authorization and transaction processing
- auth-service - validates authentication tokens
- checkout-service - validates cart and initiates payment flow

## Purpose

This repository is intended for:
- creating realistic commit history
- creating service-specific pull requests
- enabling an MCP-based GitHub fetch tool to retrieve commits and PRs
- simulating RCA scenarios across dependent services
