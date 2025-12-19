# 🎬 Quick Start Postman Setup - Video Script

A step-by-step guide to import and test the APIs in 10 minutes.

---

## 📺 VIDEO SCRIPT (10 MINUTES)

### Part 1: Installation (1 minute)

**Narration:**
"Welcome! Today we'll test the complete HRMS Payroll API using Postman. First, if you don't have Postman installed, download it from postman.com/downloads and install it."

**On Screen:**
- Show Postman download page
- Show installation in progress
- Open Postman app

---

### Part 2: Import Collection (2 minutes)

**Narration:**
"Now let's import the pre-built collection. I'll click 'File' → 'Import'"

**Steps:**
1. Open Postman
2. Click **File** in top menu
3. Select **Import**
4. Click **Upload Files**
5. Select `HRMS_Payroll_APIs.postman_collection.json`
6. Click **Import**

**On Screen:**
- Show menu navigation
- Show file browser
- Show import progress
- Confirm collection imported with "✅ HRMS Payroll APIs" visible in left sidebar

---

### Part 3: Set Up Environment (2 minutes)

**Narration:**
"Perfect! Now let's set up our environment. Click on the settings icon and add our variables."

**Steps:**
1. Click **⚙️ Environments** in left sidebar (or gear icon)
2. Click **Create New Environment**
3. Name it: `HRMS Dev`
4. Add these key-value pairs:
   - `base_url` = `http://localhost:8000/api/payroll`
   - `token` = `your_jwt_token_here` (we'll update this soon)
   - `employee_id` = `1`
   - `allowance_id` = `1`
   - `deduction_id` = `1`
   - `salary_struct_id` = `1`
   - `payslip_id` = `1`
   - `payroll_run_id` = `1`
5. Click **Save**
6. Select **HRMS Dev** in the environment dropdown (top right)

**On Screen:**
- Show environment creation panel
- Show all variables being entered
- Show "HRMS Dev" selected in dropdown

---

### Part 4: Get Authentication Token (2 minutes)

**Narration:**
"Before we can test the APIs, we need to get an authentication token. Let's create a login request."

**Steps:**
1. Right-click in collection sidebar → **Add Request**
2. Name it: `Login - Get Token`
3. Select **POST** method
4. URL: `http://localhost:8000/api/auth/login/`
5. Go to **Body** tab
6. Select **raw** and choose **JSON**
7. Paste:
```json
{
  "email": "admin@hrms.com",
  "password": "your_password"
}
```
8. Click **Send**

**On Screen:**
- Show request setup
- Show response with token
- Copy token from response

**Next Step:**
9. Copy the `token` value from response
10. Click **Environments** → **HRMS Dev** → Update `token` variable with the copied value
11. Click **Save**

**On Screen:**
- Highlight token in response
- Show environment update
- Confirm save

---

### Part 5: First API Call (2 minutes)

**Narration:**
"Now we're ready! Let's test our first endpoint - List all Allowances."

**Steps:**
1. Expand **HRMS Payroll APIs** collection in left sidebar
2. Expand **1. Allowances Management** folder
3. Click **LIST - All Allowances**
4. Click **Send**

**Expected Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "House Rent Allowance",
    "amount": "25000.00",
    "is_active": true
  }
]
```

**On Screen:**
- Show request in main panel
- Show response panel with 200 status
- Show formatted JSON response

**Narration:**
"Great! We got a successful 200 response. This means our API is working perfectly!"

---

### Part 6: Create Your First Record (1 minute)

**Narration:**
"Now let's create a new allowance. We'll go to the Create Allowance request."

**Steps:**
1. Click **CREATE - New Allowance** in the sidebar
2. In the Body, modify the JSON:
```json
{
  "name": "Dearness Allowance",
  "description": "Dearness allowance for inflation adjustment",
  "amount": 15000.00,
  "percentage": false,
  "is_active": true
}
```
3. Click **Send**

**Expected Response (201 Created):**
```json
{
  "id": 3,
  "name": "Dearness Allowance",
  "amount": "15000.00",
  "is_active": true
}
```

**On Screen:**
- Show body update
- Show 201 Created response
- Show newly created record with ID 3

**Narration:**
"Perfect! We created a new allowance with ID 3. Notice the status is 201 Created instead of 200 OK."

---

## 🚀 QUICK START CHECKLIST

After watching the video, use this checklist to verify everything works:

```
✅ Step 1: Postman Installed
   ☐ Postman app opens successfully

✅ Step 2: Collection Imported
   ☐ See "HRMS Payroll APIs" in left sidebar
   ☐ See all 10 folders (Allowances, Deductions, etc.)

✅ Step 3: Environment Setup
   ☐ Created "HRMS Dev" environment
   ☐ All 8 variables added
   ☐ "HRMS Dev" selected in dropdown

✅ Step 4: Authentication
   ☐ Login request returns 200 OK
   ☐ Token copied to environment variable
   ☐ Token shows in {{token}} variable

✅ Step 5: First API Call
   ☐ "LIST - All Allowances" returns 200 OK
   ☐ Response shows list of allowances
   ☐ JSON is properly formatted

✅ Step 6: Create Record
   ☐ "CREATE - New Allowance" returns 201 Created
   ☐ Response shows new ID
   ☐ New record is created
```

---

## 📝 QUICK REFERENCE

### Endpoints by Category

**1. Allowances (5 endpoints)**
```
POST   /allowances/              - Create
GET    /allowances/              - List all
GET    /allowances/1/            - Get one
PUT    /allowances/1/            - Update
DELETE /allowances/1/            - Delete
```

**2. Deductions (5 endpoints)**
```
POST   /deductions/              - Create
GET    /deductions/              - List all
GET    /deductions/1/            - Get one
PUT    /deductions/1/            - Update
DELETE /deductions/1/            - Delete
```

**3. Salary Structures (5 endpoints)**
```
POST   /salary-structures/       - Create
GET    /salary-structures/       - List all
GET    /salary-structures/1/     - Get one
PUT    /salary-structures/1/     - Update
DELETE /salary-structures/1/     - Delete
```

**4. Payroll Calculations (7 endpoints)**
```
GET    /calculation/preview/     - Preview payroll
POST   /calculate/               - Calculate
POST   /apply-allowances/        - Apply allowances
POST   /apply-deductions/        - Apply deductions
POST   /tax-calculate/           - Calculate tax
POST   /overtime/                - Calculate overtime
POST   /bonuses/                 - Calculate bonuses
```

**5. Payroll Runs (4 endpoints)**
```
POST   /run-draft/               - Create draft
GET    /run-list/                - List all
POST   /tests/single-employee/   - Test single
POST   /manual-adjustment/       - Adjust manually
```

**6. Payslips (4 endpoints)**
```
POST   /payslips/generate/       - Generate
GET    /payslips/1/              - Get one
GET    /payslips/1/download/     - Download PDF
POST   /payslips/email/          - Email
```

**7. Tax Brackets (6 endpoints)**
```
POST   /tax-brackets/            - Create
GET    /tax-brackets/            - List all
GET    /tax-brackets/1/          - Get one
PUT    /tax-brackets/1/          - Update
DELETE /tax-brackets/1/          - Delete
GET    /tax-brackets/current/    - Current
```

**8. Integrations (3 endpoints)**
```
GET    /integrations/attendance/ - Attendance data
GET    /integrations/leave/      - Leave data
POST   /integrations/bank-export/ - Export to bank
```

**9. Reports (3 endpoints)**
```
GET    /reports/payroll-summary/ - Payroll summary
GET    /reports/tax/             - Tax report
GET    /reports/audit-trails/    - Audit trail
```

**10. Roles (2 endpoints)**
```
GET    /roles/                   - List roles
GET    /roles/1/permissions/     - Get permissions
```

---

## 🎯 COMMON TASKS

### Task 1: Test Complete Payroll Flow

**Timeline: 15 minutes**

1. **Create Setup Data (5 min)**
   - Create 2-3 allowances
   - Create 1-2 deductions
   - Create salary structure

2. **Test Calculations (5 min)**
   - Get payroll preview
   - Calculate tax
   - Calculate overtime
   - Apply allowances & deductions

3. **Generate & Distribute (5 min)**
   - Create payroll run
   - Generate payslips
   - Download PDF
   - Email payslips

### Task 2: Test Tax Calculations

**Timeline: 10 minutes**

1. Create tax bracket
2. Get current tax bracket
3. Test multiple salary levels
4. Verify calculations

### Task 3: Test Integrations

**Timeline: 8 minutes**

1. Get attendance data
2. Get leave data
3. Test bank export

---

## 🔍 DEBUGGING TIPS

### 401 Unauthorized
- ❌ Problem: Auth token missing or expired
- ✅ Solution: 
  1. Go to "Login - Get Token" request
  2. Send it again
  3. Copy new token
  4. Paste in environment

### 404 Not Found
- ❌ Problem: Wrong resource ID
- ✅ Solution:
  1. First list the resource (GET /allowances/)
  2. Copy an ID from response
  3. Use that ID in the URL

### 400 Bad Request
- ❌ Problem: Invalid JSON or missing field
- ✅ Solution:
  1. Check JSON syntax (proper quotes, commas)
  2. Verify required fields are present
  3. Check data types match API spec

### 500 Server Error
- ❌ Problem: Server-side issue
- ✅ Solution:
  1. Check Django server is running
  2. Check database is connected
  3. Check server logs for errors

---

## 📚 RESOURCES

- **Postman Docs:** https://learning.postman.com/docs/
- **API Guide:** `POSTMAN_TESTING_GUIDE.md`
- **Collection File:** `HRMS_Payroll_APIs.postman_collection.json`
- **Server URL:** `http://localhost:8000/api/payroll`

---

## ✨ TIPS & TRICKS

**💡 Pro Tip 1: Save Responses as Examples**
- Click response → "..." → "Save as example"
- Now you have a reference for future requests

**💡 Pro Tip 2: Use Tests Tab**
- Add automated tests to verify responses
- Check status code, response time, etc.

**💡 Pro Tip 3: Create Test Collections**
- Group related tests together
- Run all tests with "Run Collection"

**💡 Pro Tip 4: Use Pre-request Scripts**
- Automatically set variables
- Generate dynamic data

**💡 Pro Tip 5: Export Results**
- Generate reports of your tests
- Share test results with team

---

## 🎓 LEARNING PATH

**Beginner (30 min)**
- Import collection
- Set up environment
- Make first API call (LIST)

**Intermediate (1-2 hours)**
- Create records (POST)
- Update records (PUT)
- Delete records (DELETE)
- Test all CRUD operations

**Advanced (2-4 hours)**
- Test complex workflows
- Test error scenarios
- Create test suites
- Automate testing

---

## 📊 SUCCESS METRICS

✅ You're successful when:
- All 53 API endpoints show 200/201 status codes
- No 401 (unauthorized) errors
- No 404 (not found) errors
- Response times are under 1 second
- All data is correctly formatted

---

**Last Updated:** December 15, 2025  
**Version:** 1.0  
**Status:** Complete and Ready to Use  

🎉 **Happy Testing!** 🎉
