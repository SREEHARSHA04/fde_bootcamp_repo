# Architecture Overview

## Services

### auth-service
Responsible for validating bearer tokens and returning token status.

### payment-service
Responsible for authorizing and processing payments.

### checkout-service
Responsible for validating checkout requests, verifying auth state,
and initiating the payment flow.

## High-level request flow

1. Client sends checkout request
2. checkout-service validates request payload
3. checkout-service verifies token through auth-service
4. checkout-service initiates payment through payment-service
5. Response is returned to caller
