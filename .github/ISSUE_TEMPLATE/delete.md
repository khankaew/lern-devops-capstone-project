---
name: Delete an account from the service
about: Capstone user story
title: "[FEATURE] Delete an account from the service"
labels:
  - enhancement
assignees: []
---

## Feature Description:
**Feature**: Delete an account from the service

**As a** customer account manager  
**I need** to delete an account from the service
**So that** I can remove a no longer needed customer account

**As a** frontend developer 
**I need** an additional REST API endpoint
**So that** I can develop a view for the user to delete a customer account

<br>
<br>

 ## Details and Assumptions:
 - Someone else already developed the database model and a Python Flask-based REST API with an endpoint to create a customer account.

<br>
<br>

 ## Acceptance Criteria:
1) Acceptance Criteria / Scenario:  
- If I call to a REST API endpoint with the customer information, the corresponding account information is deleted and can no longer be found
