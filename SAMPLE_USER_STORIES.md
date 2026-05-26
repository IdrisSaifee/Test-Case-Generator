# Sample User Stories for Testing

## User Story 1: Product Search

**Title**: User searches for products by category

**Description**:
As a user, I want to search for products by category so that I can find relevant items quickly.

**Acceptance Criteria**:
- Search should filter results by selected category
- Results should display within 2 seconds
- No results message for empty categories
- Search should be case-insensitive
- Recently viewed categories should be highlighted

**Notes**:
- This is a core feature for e-commerce platforms
- Performance is critical for user experience
- Should handle special characters in category names

---

## User Story 2: User Registration

**Title**: New user registration with email validation

**Description**:
As a new user, I want to create an account with my email and password so that I can access the platform.

**Acceptance Criteria**:
- Email validation should follow RFC 5322 standard
- Password must be at least 8 characters with mixed case and numbers
- Duplicate email registration should be prevented
- Email confirmation link should expire in 24 hours
- User should receive confirmation email within 1 minute
- Support both social login (Google, GitHub) and email/password

**Notes**:
- Security is paramount - implement rate limiting
- Email delivery should be resilient to temporary failures
- Consider GDPR compliance

---

## User Story 3: Shopping Cart Management

**Title**: User manages items in shopping cart

**Description**:
As a customer, I want to add, remove, and modify quantities of items in my shopping cart so that I can purchase exactly what I need.

**Acceptance Criteria**:
- Cart should persist across browser sessions
- Quantity should not exceed stock availability
- Total price should update in real-time
- Applying coupon codes should update the total
- Cart should show item count in header
- Empty cart should display helpful message with suggestions

**Notes**:
- Performance critical for large catalogs
- Need to handle inventory synchronization
- Cart abandonment analytics important

---

## User Story 4: Payment Processing

**Title**: Secure payment processing for orders

**Description**:
As a customer, I want to securely pay for my order using multiple payment methods so that I can complete my purchase efficiently.

**Acceptance Criteria**:
- Support credit card, PayPal, and Apple Pay
- Payment should be PCI-DSS compliant
- Transaction confirmation should appear within 5 seconds
- Failed transactions should show clear error messages
- Users should receive order confirmation email
- Refund should be processed within 5 business days

**Notes**:
- Security and compliance are critical
- Error handling must be robust
- Implement fraud detection

---

## User Story 5: Password Reset

**Title**: User initiates password reset flow

**Description**:
As a user, I want to reset my password if I forget it so that I can regain access to my account.

**Acceptance Criteria**:
- Reset link should be sent to registered email
- Reset link should expire after 1 hour
- New password should not match previous 5 passwords
- Reset should clear all active sessions
- User should receive notification of password change
- Support for security questions as alternate verification

**Notes**:
- Implement rate limiting to prevent abuse
- Log password reset attempts for security audit
- Consider implementing 2FA

---

## How to Use These Samples

1. Copy any user story above
2. Paste into the Test Case Generator app
3. Click "Generate Test Cases"
4. Review and export in your preferred format

These examples cover various domains:
- E-commerce (Stories 1, 3, 4)
- User Management (Stories 2, 5)
- Security (Stories 2, 4, 5)
- Performance (Stories 1, 3, 4)
