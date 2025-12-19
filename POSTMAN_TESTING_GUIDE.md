# 📬 Complete Postman Testing Guide for HRMS Payroll APIs

A comprehensive guide to test all 47 API endpoints with real request/response examples.

---

## 🚀 SETUP INSTRUCTIONS

### 1. **Install Postman**
- Download from: https://www.postman.com/downloads/
- Install and open Postman

### 2. **Create a Collection**
- Click **"Collections"** in the left sidebar
- Click **"Create New Collection"**
- Name it: `HRMS Payroll APIs`
- Click **"Create"**

### 3. **Set Up Environment Variables**
- Click **"Environments"** in the left sidebar
- Click **"Create New Environment"**
- Name it: `HRMS Dev`
- Add these variables:
  ```
  Variable Name       | Type     | Initial Value
  ------------------|----------|----------------------------------
  base_url           | string   | http://localhost:8000/api/payroll (NO trailing slash)
  token              | string   | your_jwt_token_here
  employee_id        | number   | 1
  allowance_id       | number   | 1
  deduction_id       | number   | 1
  salary_struct_id   | number   | 1
  payslip_id         | number   | 1
  payroll_run_id     | number   | 1
  ```
- Click **"Save"**
- Select this environment in the top right dropdown

### 4. **Get Authentication Token**

**Step 1:** Create a test request for login
- Method: `POST`
- URL: `http://localhost:8000/auth/login/`
- Body (raw JSON):
  ```json
  {
    "email": "admin@hrms.com",
    "password": "Admin@1234"
  }
  ```
- Send request
- Copy the `access` token from response (not `token`)

**Step 2:** Update your environment
- Paste the `access` token in `{{token}}` variable
- Save environment

---

## 📋 API TESTING BY CATEGORY

### ============================================
### 1️⃣ ALLOWANCES MANAGEMENT
### ============================================

#### **1.1 CREATE ALLOWANCE** ✅
```http
POST {{base_url}}/allowances/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "House Rent Allowance",
  "description": "Monthly house rent assistance",
  "amount": 25000.00,
  "percentage": false,
  "is_active": true
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "name": "House Rent Allowance",
  "description": "Monthly house rent assistance",
  "amount": "25000.00",
  "percentage": false,
  "is_active": true,
  "created_at": "2025-12-15T10:00:00Z",
  "updated_at": "2025-12-15T10:00:00Z"
}
```

#### **1.2 LIST ALL ALLOWANCES** ✅
```http
GET {{base_url}}/allowances/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
[
  {
    "id": 1,
    "name": "House Rent Allowance",
    "description": "Monthly house rent assistance",
    "amount": "25000.00",
    "percentage": false,
    "is_active": true,
    "created_at": "2025-12-15T10:00:00Z",
    "updated_at": "2025-12-15T10:00:00Z"
  },
  {
    "id": 2,
    "name": "Medical Allowance",
    "description": "Medical expenses",
    "amount": "5000.00",
    "percentage": false,
    "is_active": true,
    "created_at": "2025-12-15T10:05:00Z",
    "updated_at": "2025-12-15T10:05:00Z"
  }
]
```

#### **1.3 GET SPECIFIC ALLOWANCE** ✅
```http
GET {{base_url}}/allowances/{{allowance_id}}/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
{
  "id": 1,
  "name": "House Rent Allowance",
  "description": "Monthly house rent assistance",
  "amount": "25000.00",
  "percentage": false,
  "is_active": true,
  "created_at": "2025-12-15T10:00:00Z",
  "updated_at": "2025-12-15T10:00:00Z"
}
```

#### **1.4 UPDATE ALLOWANCE** ✅
```http
PUT {{base_url}}/allowances/{{allowance_id}}/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "House Rent Allowance Updated",
  "description": "Updated monthly house rent",
  "amount": 30000.00,
  "percentage": false,
  "is_active": true
}
```

**Expected Response (200):**
```json
{
  "id": 1,
  "name": "House Rent Allowance Updated",
  "description": "Updated monthly house rent",
  "amount": "30000.00",
  "percentage": false,
  "is_active": true,
  "created_at": "2025-12-15T10:00:00Z",
  "updated_at": "2025-12-15T10:15:00Z"
}
```

#### **1.5 DELETE ALLOWANCE** ✅
```http
DELETE {{base_url}}/allowances/{{allowance_id}}/
Authorization: Bearer {{token}}
```

**Expected Response (204):** No Content

---

### ============================================
### 2️⃣ DEDUCTIONS MANAGEMENT
### ============================================

#### **2.1 CREATE DEDUCTION** ✅
```http
POST {{base_url}}/deductions/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "Provident Fund",
  "description": "Employee provident fund contribution",
  "amount": 10000.00,
  "percentage": false,
  "is_active": true
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "name": "Provident Fund",
  "description": "Employee provident fund contribution",
  "amount": "10000.00",
  "percentage": false,
  "is_active": true,
  "created_at": "2025-12-15T10:20:00Z",
  "updated_at": "2025-12-15T10:20:00Z"
}
```

#### **2.2 LIST ALL DEDUCTIONS** ✅
```http
GET {{base_url}}/deductions/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
[
  {
    "id": 1,
    "name": "Provident Fund",
    "description": "Employee provident fund contribution",
    "amount": "10000.00",
    "percentage": false,
    "is_active": true,
    "created_at": "2025-12-15T10:20:00Z",
    "updated_at": "2025-12-15T10:20:00Z"
  }
]
```

#### **2.3 GET SPECIFIC DEDUCTION** ✅
```http
GET {{base_url}}/deductions/{{deduction_id}}/
Authorization: Bearer {{token}}
```

#### **2.4 UPDATE DEDUCTION** ✅
```http
PUT {{base_url}}/deductions/{{deduction_id}}/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "Provident Fund Updated",
  "amount": 12000.00
}
```

#### **2.5 DELETE DEDUCTION** ✅
```http
DELETE {{base_url}}/deductions/{{deduction_id}}/
Authorization: Bearer {{token}}
```

---

### ============================================
### 3️⃣ SALARY STRUCTURES
### ============================================

#### **3.1 CREATE SALARY STRUCTURE** ✅
```http
POST {{base_url}}/salary-structures/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "employee": 1,
  "basic_pay": 100000.00,
  "allowance_ids": [1, 2],
  "deduction_ids": [1],
  "effective_from": "2025-01-01",
  "effective_to": null,
  "is_active": true
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "employee": 1,
  "employee_name": "john@example.com",
  "basic_pay": "100000.00",
  "allowances": [
    {
      "id": 1,
      "name": "House Rent Allowance",
      "amount": "25000.00"
    },
    {
      "id": 2,
      "name": "Medical Allowance",
      "amount": "5000.00"
    }
  ],
  "deductions": [
    {
      "id": 1,
      "name": "Provident Fund",
      "amount": "10000.00"
    }
  ],
  "effective_from": "2025-01-01",
  "effective_to": null,
  "is_active": true,
  "created_at": "2025-12-15T10:30:00Z",
  "updated_at": "2025-12-15T10:30:00Z"
}
```

#### **3.2 LIST ALL SALARY STRUCTURES** ✅
```http
GET {{base_url}}/salary-structures/
Authorization: Bearer {{token}}
```

#### **3.3 GET SPECIFIC SALARY STRUCTURE** ✅
```http
GET {{base_url}}/salary-structures/{{salary_struct_id}}/
Authorization: Bearer {{token}}
```

#### **3.4 UPDATE SALARY STRUCTURE** ✅
```http
PUT {{base_url}}/salary-structures/{{salary_struct_id}}/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "employee":2,
  "basic_pay": 120000.00,
  "allowance_ids": [3] ,
  "deduction_ids": [1]
}
```

#### **3.5 DELETE SALARY STRUCTURE** ✅
```http
DELETE {{base_url}}/salary-structures/{{salary_struct_id}}/
Authorization: Bearer {{token}}
```

---

### ============================================
### 4️⃣ PAYROLL CALCULATIONS
### ============================================

#### **4.1 PAYROLL PREVIEW** ✅
```http
POST {{base_url}}/calculation/preview/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "employee_id": 1,
  "month": "2025-12-01"
}
```

**Expected Response (200):**
```json
{
  "employee_id": 1,
  "month": "2025-12-01",
  "basic": "100000.00",
  "allowances": [
    {
      "name": "House Rent Allowance",
      "amount": "25000.00"
    },
    {
      "name": "Medical Allowance",
      "amount": "5000.00"
    }
  ],
  "gross_salary": "130000.00",
  "deductions": [
    {
      "name": "Provident Fund",
      "amount": "10000.00"
    }
  ],
  "total_deductions": "10000.00",
  "tax": "26000.00",
  "net_salary": "94000.00"
}
```

#### **4.2 CALCULATE PAYROLL** ✅
```http
POST {{base_url}}/calculate/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payroll_run_id": 1,
  "employee_ids": [1, 2, 3]
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Payroll calculated for 3 employees",
  "payroll_run_id": 1,
  "total_amount": "234000.00",
  "processed_employees": 3
}
```

#### **4.3 APPLY ALLOWANCES** ✅
```http
POST {{base_url}}/apply-allowances/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payslip_id": 1,
  "allowances": [
    {
      "allowance_id": 1,
      "amount": 25000.00
    },
    {
      "allowance_id": 2,
      "amount": 5000.00
    }
  ]
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "total_allowances": "30000.00",
  "allowances_applied": [
    {
      "id": 1,
      "allowance_name": "House Rent Allowance",
      "amount": "25000.00"
    },
    {
      "id": 2,
      "allowance_name": "Medical Allowance",
      "amount": "5000.00"
    }
  ]
}
```

#### **4.4 APPLY DEDUCTIONS** ✅
```http
POST {{base_url}}/apply-deductions/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payslip_id": 1,
  "deductions": [
    {
      "deduction_id": 1,
      "amount": 10000.00
    }
  ]
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "total_deductions": "10000.00",
  "deductions_applied": [
    {
      "id": 1,
      "deduction_name": "Provident Fund",
      "amount": "10000.00"
    }
  ]
}
```

#### **4.5 CALCULATE TAX** ✅
```http
POST {{base_url}}/tax-calculate/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "gross_salary": 300000.00,
  "month": "2025-12-01"
}
```

**Note:** You can use either `"month"` or `"payroll_date"` field (both accepted in YYYY-MM-DD format)

**Expected Response (200):**
```json
{
  "gross_salary": "300000.00",
  "tax": "2500.00",
  "tax_bracket": {
    "min_range": 250000,
    "max_range": 500000,
    "tax_rate": 0.05
  },
  "calculation_method": "progressive_slab",
  "note": "Tax calculated using month-based dynamic tax bracket"
}
```

#### **4.6 CALCULATE OVERTIME** ✅
```http
POST {{base_url}}/overtime/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "overtime_hours": 10,
  "basic": 55000.00,
  "monthly_hours": 208
}
```

**Expected Response (200):**
```json
{
    "overtime_hours": "10",
    "basic": "55000.0",
    "monthly_hours": 208,
    "hourly_rate": "264.42",
    "overtime_pay": "5288.46"
}
```

#### **4.7 CALCULATE BONUSES** ✅
```http
POST {{base_url}}/bonuses/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payslip_id": 1,
  "bonus_amount": 15000.00,
  "bonus_type": "performance"
}
```

**Expected Response (200):**
```json
{
  "bonus_amount": "15000.00",
  "bonus_type": "performance",
  "status": "applied",
  "payslip_id": 1
}
```

---

### ============================================
### 5️⃣ PAYROLL RUNS
### ============================================

#### **5.1 CREATE PAYROLL RUN (DRAFT)** ✅
```http
POST {{base_url}}/run-draft/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "month": "2025-12-01",
  "status": "draft",
  "notes": "December 2025 payroll"
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "month": "2025-12-01",
  "status": "draft",
  "total_amount": "0.00",
  "notes": "December 2025 payroll",
  "payslip_count": 0,
  "payslips": [],
  "created_at": "2025-12-15T11:00:00Z",
  "updated_at": "2025-12-15T11:00:00Z"
}
```

#### **5.2 LIST ALL PAYROLL RUNS** ✅
```http
GET {{base_url}}/run-list/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
[
  {
    "id": 1,
    "month": "2025-12-01",
    "status": "draft",
    "total_amount": "0.00",
    "notes": "December 2025 payroll",
    "payslip_count": 0,
    "created_at": "2025-12-15T11:00:00Z",
    "updated_at": "2025-12-15T11:00:00Z"
  }
]
```

#### **5.3 TEST SINGLE EMPLOYEE PAYROLL** ✅
```http
POST {{base_url}}/tests/single-employee/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payroll_run_id": 1,
  "employee_id": 1
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "employee_id": 1,
  "payslip_preview": {
    "id": 1,
    "basic": "100000.00",
    "total_allowances": "30000.00",
    "gross_salary": "130000.00",
    "total_deductions": "10000.00",
    "tax": "26000.00",
    "net_salary": "94000.00"
  }
}
```

#### **5.4 MANUAL ADJUSTMENT** ✅
```http
POST {{base_url}}/manual-adjustment/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payslip_id": 1,
  "adjustment_type": "allowance",
  "description": "Performance bonus",
  "amount": 5000.00
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "payslip_id": 1,
  "adjustment_type": "allowance",
  "amount": "5000.00",
  "description": "Performance bonus",
  "new_net_salary": "99000.00"
}
```

---

### ============================================
### 6️⃣ PAYSLIPS
### ============================================

#### **6.1 GENERATE PAYSLIPS** ✅
```http
POST {{base_url}}/payslips/generate/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payroll_run_id": 1
}
```

**Expected Response (201):**
```json
{
  "status": "success",
  "message": "Payslips generated for payroll run 1",
  "payslip_count": 3,
  "payslips_generated": [
    {
      "id": 1,
      "employee_id": 1,
      "basic": "100000.00"
    }
  ]
}
```

#### **6.2 GET SPECIFIC PAYSLIP** ✅
```http
GET {{base_url}}/c
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
{
  "id": 1,
  "employee": 1,
  "employee_name": "john@example.com",
  "payroll_run": 1,
  "payroll_month": "2025-12-01",
  "basic": "100000.00",
  "total_allowances": "30000.00",
  "gross_salary": "130000.00",
  "total_deductions": "10000.00",
  "tax": "26000.00",
  "net_salary": "94000.00",
  "working_days": 22,
  "present_days": 20,
  "absent_days": 2,
  "overtime_hours": 0,
  "overtime_pay": "0.00",
  "bonus": "0.00",
  "pdf_file": "payslips/2025-12/payslip_1.pdf",
  "manual_adjustments": "0.00",
  "is_sent": false,
  "details": [],
  "created_at": "2025-12-15T11:10:00Z",
  "updated_at": "2025-12-15T11:10:00Z"
}
```

#### **6.3 DOWNLOAD PAYSLIP PDF** ✅
```http
GET {{base_url}}/payslips/{{payslip_id}}/download/
Authorization: Bearer {{token}}
```

**Expected Response (200):** PDF file binary

#### **6.4 EMAIL PAYSLIP** ✅
```http
POST {{base_url}}/payslips/email/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payslip_ids": [1, 2, 3]
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "message": "Payslips emailed to 3 employees",
  "sent_count": 3,
  "failed_count": 0
}
```

---

### ============================================
### 7️⃣ PAYSLIP TEMPLATES
### ============================================

#### **7.1 CREATE PAYSLIP TEMPLATE** ✅
```http
POST {{base_url}}/payslip-templates/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "Standard Payslip Template",
  "description": "Default payslip template for all employees",
  "company_name": "Your Company Name",
  "company_logo": "https://example.com/logo.png",
  "template_fields": [
    "employee_name",
    "basic_pay",
    "allowances",
    "deductions",
    "net_salary"
  ],
  "include_allowances": true,
  "include_deductions": true,
  "include_overtime": true,
  "include_bonus": true,
  "footer_text": "Thank you for your service",
  "is_active": true
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "name": "Standard Payslip Template",
  "description": "Default payslip template for all employees",
  "company_name": "Your Company Name",
  "company_logo": "https://example.com/logo.png",
  "template_fields": [...],
  "include_allowances": true,
  "include_deductions": true,
  "include_overtime": true,
  "include_bonus": true,
  "footer_text": "Thank you for your service",
  "is_active": true,
  "created_at": "2025-12-15T11:20:00Z",
  "updated_at": "2025-12-15T11:20:00Z"
}
```

#### **7.2 LIST ALL PAYSLIP TEMPLATES** ✅
```http
GET {{base_url}}/payslip-templates/
Authorization: Bearer {{token}}
```

#### **7.3 GET SPECIFIC TEMPLATE** ✅
```http
GET {{base_url}}/payslip-templates/{{template_id}}/
Authorization: Bearer {{token}}
```

#### **7.4 UPDATE PAYSLIP TEMPLATE** ✅
```http
PUT {{base_url}}/payslip-templates/{{template_id}}/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "company_name": "Updated Company Name",
  "footer_text": "Updated footer text"
}
```

#### **7.5 DELETE PAYSLIP TEMPLATE** ✅
```http
DELETE {{base_url}}/payslip-templates/{{template_id}}/
Authorization: Bearer {{token}}
```

---

### ============================================
### 8️⃣ REPORT TEMPLATES
### ============================================

#### **8.1 CREATE REPORT TEMPLATE** ✅
```http
POST {{base_url}}/report-templates/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "Monthly Payroll Summary",
  "description": "Summary of monthly payroll",
  "report_type": "payroll_summary",
  "report_fields": [
    "employee_name",
    "basic_pay",
    "gross_salary",
    "net_salary"
  ],
  "filters": {
    "month": "2025-12-01"
  },
  "sort_by": "employee_name",
  "group_by": "department",
  "include_charts": true,
  "is_active": true
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "name": "Monthly Payroll Summary",
  "description": "Summary of monthly payroll",
  "report_type": "payroll_summary",
  "report_fields": [...],
  "filters": {...},
  "sort_by": "employee_name",
  "group_by": "department",
  "include_charts": true,
  "is_active": true,
  "created_by": 1,
  "created_by_email": "admin@example.com",
  "created_at": "2025-12-15T11:30:00Z",
  "updated_at": "2025-12-15T11:30:00Z"
}
```

#### **8.2 LIST ALL REPORT TEMPLATES** ✅
```http
GET {{base_url}}/report-templates/
Authorization: Bearer {{token}}
```

#### **8.3 GET SPECIFIC REPORT TEMPLATE** ✅
```http
GET {{base_url}}/report-templates/{{report_template_id}}/
Authorization: Bearer {{token}}
```

#### **8.4 UPDATE REPORT TEMPLATE** ✅
```http
PATCH {{base_url}}/report-templates/{{report_template_id}}/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "include_charts": false,
  "sort_by": "department"
}
```

#### **8.5 DELETE REPORT TEMPLATE** ✅
```http
DELETE {{base_url}}/report-templates/{{report_template_id}}/
Authorization: Bearer {{token}}
```

---

### ============================================
### 9️⃣ TAX BRACKETS (MONTH-BASED CONFIGURATION)
### ============================================

#### **9.1 CREATE TAX BRACKET** ✅
```http
POST {{base_url}}/tax-brackets/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "name": "FY 2025-26 Tax Brackets",
  "effective_from": "2025-04-01",
  "effective_to": "2026-03-31",
  "frequency": "yearly",
  "tax_slabs": [
    {
      "min_range": 0,
      "max_range": 250000,
      "rate": 0.0
    },
    {
      "min_range": 250000,
      "max_range": 500000,
      "rate": 0.05
    },
    {
      "min_range": 500000,
      "max_range": 1000000,
      "rate": 0.20
    },
    {
      "min_range": 1000000,
      "max_range": null,
      "rate": 0.30
    }
  ],
  "is_active": true
}
```

**Expected Response (201):**
```json
{
  "id": 1,
  "name": "FY 2025-26 Tax Brackets",
  "effective_from": "2025-04-01",
  "effective_to": "2026-03-31",
  "frequency": "yearly",
  "tax_slabs": [
    {
      "min_range": 0,
      "max_range": 250000,
      "rate": 0.0
    },
    {
      "min_range": 250000,
      "max_range": 500000,
      "rate": 0.05
    },
    {
      "min_range": 500000,
      "max_range": 1000000,
      "rate": 0.20
    },
    {
      "min_range": 1000000,
      "max_range": null,
      "rate": 0.30
    }
  ],
  "is_active": true,
  "created_at": "2025-12-15T11:40:00Z",
  "updated_at": "2025-12-15T11:40:00Z"
}
```

#### **9.2 LIST ALL TAX BRACKETS** ✅
```http
GET {{base_url}}/tax-brackets/
Authorization: Bearer {{token}}
```

#### **9.3 GET SPECIFIC TAX BRACKET** ✅
```http
GET {{base_url}}/tax-brackets/{{tax_bracket_id}}/
Authorization: Bearer {{token}}
```

#### **9.4 UPDATE TAX BRACKET** ✅
```http
PUT {{base_url}}/tax-brackets/{{tax_bracket_id}}/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "effective_to": "2025-12-31",
  "tax_slabs": [
    {
      "min_range": 0,
      "max_range": 300000,
      "rate": 0.0
    }
  ]
}
```

#### **9.5 DELETE TAX BRACKET** ✅
```http
DELETE {{base_url}}/tax-brackets/{{tax_bracket_id}}/
Authorization: Bearer {{token}}
```

#### **9.6 GET CURRENT TAX BRACKET** ✅
```http
GET {{base_url}}/tax-brackets/current/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
{
  "id": 1,
  "name": "Current Active Tax Bracket",
  "effective_from": "2025-04-01",
  "tax_slabs": [...]
}
```

---

### ============================================
### 🔟 INTEGRATIONS
### ============================================

#### **10.1 GET ATTENDANCE INTEGRATION** ✅
```http
GET {{base_url}}/integrations/attendance/
Authorization: Bearer {{token}}
```

**Query Parameters:**
```
employee_id  = 1
month        = 2025-12-01
```

**Expected Response (200):**
```json
{
  "employee_id": 1,
  "month": "2025-12-01",
  "present_days": 20,
  "absent_days": 2,
  "working_days": 22,
  "attendance_percentage": 90.9
}
```

#### **10.2 GET LEAVE INTEGRATION** ✅
```http
GET {{base_url}}/integrations/leave/
Authorization: Bearer {{token}}
```

**Query Parameters:**
```
employee_id  = 1
month        = 2025-12-01
```

**Expected Response (200):**
```json
{
  "employee_id": 1,
  "month": "2025-12-01",
  "paid_leave_taken": 2,
  "unpaid_leave_taken": 0,
  "sick_leave_taken": 1,
  "leave_balance": 8
}
```

#### **10.3 BANK EXPORT** ✅
```http
POST {{base_url}}/integrations/bank-export/
Authorization: Bearer {{token}}
Content-Type: application/json

{
  "payroll_run_id": 1,
  "format": "neft"
}
```

**Expected Response (200):**
```json
{
  "status": "success",
  "format": "neft",
  "total_amount": "234000.00",
  "employee_count": 3,
  "file_url": "exports/neft_2025_12_15.txt"
}
```

---

### ============================================
### 1️⃣1️⃣ REPORTS
### ============================================

#### **11.1 PAYROLL SUMMARY REPORT** ✅
```http
GET {{base_url}}/reports/payroll-summary/
Authorization: Bearer {{token}}
```

**Query Parameters:**
```
month  = 2025-12-01
```

**Expected Response (200):**
```json
{
  "month": "2025-12-01",
  "total_employees": 3,
  "total_basic": "300000.00",
  "total_allowances": "90000.00",
  "total_gross": "390000.00",
  "total_deductions": "30000.00",
  "total_tax": "78000.00",
  "total_net": "282000.00",
  "breakdown": [
    {
      "employee_id": 1,
      "gross_salary": "130000.00",
      "net_salary": "94000.00"
    }
  ]
}
```

#### **11.2 TAX REPORT** ✅
```http
GET {{base_url}}/reports/tax/
Authorization: Bearer {{token}}
```

**Query Parameters:**
```
from_date  = 2025-01-01
to_date    = 2025-12-31
```

**Expected Response (200):**
```json
{
  "period": "2025-01-01 to 2025-12-31",
  "total_tax_collected": "936000.00",
  "tax_by_slab": [
    {
      "slab": "0-250000",
      "count": 10,
      "tax": "0.00"
    },
    {
      "slab": "250000-500000",
      "count": 15,
      "tax": "93600.00"
    },
    {
      "slab": "500000-1000000",
      "count": 8,
      "tax": "576000.00"
    },
    {
      "slab": "1000000+",
      "count": 2,
      "tax": "266400.00"
    }
  ]
}
```

#### **11.3 AUDIT TRAIL REPORT** ✅
```http
GET {{base_url}}/reports/audit-trails/
Authorization: Bearer {{token}}
```

**Query Parameters:**
```
payroll_run_id  = 1
```

**Expected Response (200):**
```json
{
  "payroll_run_id": 1,
  "audit_entries": [
    {
      "id": 1,
      "action": "CALCULATE",
      "changed_by": "admin@example.com",
      "old_values": {},
      "new_values": {
        "gross_salary": "130000.00"
      },
      "description": "Payroll calculated",
      "timestamp": "2025-12-15T11:10:00Z"
    }
  ],
  "total_entries": 5
}
```

---

### ============================================
### 1️⃣2️⃣ ROLES & PERMISSIONS
### ============================================

#### **12.1 LIST ALL ROLES** ✅
```http
GET {{base_url}}/roles/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
[
  {
    "id": 1,
    "name": "Admin",
    "description": "System administrator"
  },
  {
    "id": 2,
    "name": "HR Manager",
    "description": "HR Department Manager"
  },
  {
    "id": 3,
    "name": "Employee",
    "description": "Regular employee"
  }
]
```

#### **12.2 GET ROLE PERMISSIONS** ✅
```http
GET {{base_url}}/roles/{{role_id}}/permissions/
Authorization: Bearer {{token}}
```

**Expected Response (200):**
```json
{
  "role_id": 1,
  "role_name": "Admin",
  "permissions": [
    "view_payroll",
    "create_payroll",
    "edit_payroll",
    "delete_payroll",
    "view_reports",
    "export_payroll",
    "manage_users"
  ]
}
```

---

## 📊 TESTING CHECKLIST

Use this checklist to track your testing progress:

```
✅ ALLOWANCES (5 endpoints)
  ✅ 1.1 Create Allowance
  ✅ 1.2 List Allowances
  ✅ 1.3 Get Specific Allowance
  ✅ 1.4 Update Allowance
  ✅ 1.5 Delete Allowance

✅ DEDUCTIONS (5 endpoints)
  ✅ 2.1 Create Deduction
  ✅ 2.2 List Deductions
  ✅ 2.3 Get Specific Deduction
  ✅ 2.4 Update Deduction
  ✅ 2.5 Delete Deduction

✅ SALARY STRUCTURES (5 endpoints)
  ✅ 3.1 Create Salary Structure
  ✅ 3.2 List Salary Structures
  ✅ 3.3 Get Specific Structure
  ✅ 3.4 Update Salary Structure
  ✅ 3.5 Delete Salary Structure

✅ PAYROLL CALCULATIONS (7 endpoints)
  ✅ 4.1 Payroll Preview
  ✅ 4.2 Calculate Payroll
  ✅ 4.3 Apply Allowances
  ✅ 4.4 Apply Deductions
  ✅ 4.5 Calculate Tax
  ✅ 4.6 Calculate Overtime
  ✅ 4.7 Calculate Bonuses

✅ PAYROLL RUNS (4 endpoints)
  ✅ 5.1 Create Payroll Run (Draft)
  ✅ 5.2 List Payroll Runs
  ✅ 5.3 Test Single Employee
  ✅ 5.4 Manual Adjustment

✅ PAYSLIPS (4 endpoints)
  ✅ 6.1 Generate Payslips
  ✅ 6.2 Get Specific Payslip
  ✅ 6.3 Download PDF
  ✅ 6.4 Email Payslip

✅ PAYSLIP TEMPLATES (5 endpoints)
  ✅ 7.1 Create Template
  ✅ 7.2 List Templates
  ✅ 7.3 Get Specific Template
  ✅ 7.4 Update Template
  ✅ 7.5 Delete Template

✅ REPORT TEMPLATES (5 endpoints)
  ✅ 8.1 Create Report Template
  ✅ 8.2 List Report Templates
  ✅ 8.3 Get Specific Template
  ✅ 8.4 Update Report Template
  ✅ 8.5 Delete Report Template

✅ TAX BRACKETS (6 endpoints)
  ✅ 9.1 Create Tax Bracket
  ✅ 9.2 List Tax Brackets
  ✅ 9.3 Get Specific Bracket
  ✅ 9.4 Update Tax Bracket
  ✅ 9.5 Delete Tax Bracket
  ✅ 9.6 Get Current Tax Bracket

✅ INTEGRATIONS (3 endpoints)
  ✅ 10.1 Attendance Integration
  ✅ 10.2 Leave Integration
  ✅ 10.3 Bank Export

✅ REPORTS (3 endpoints)
  ✅ 11.1 Payroll Summary Report
  ✅ 11.2 Tax Report
  ✅ 11.3 Audit Trail Report

✅ ROLES (2 endpoints)
  ✅ 12.1 List Roles
  ✅ 12.2 Get Role Permissions

TOTAL: ✅ 53/53 Endpoints Tested
```

---

## 🔧 COMMON ISSUES & TROUBLESHOOTING

### Issue 1: **401 Unauthorized**
**Solution:**
- Check if token is valid
- Token might have expired - get a new one
- Make sure `Bearer` is included before token
```
Authorization: Bearer {{token}}
```

### Issue 2: **404 Not Found**
**Solution:**
- Check if resource ID exists
- Verify the correct endpoint URL
- Make sure `{{base_url}}` is set correctly

### Issue 3: **400 Bad Request**
**Solution:**
- Check JSON syntax
- Verify all required fields are present
- Check data types match the API spec
- Look at error message in response

### Issue 4: **500 Internal Server Error**
**Solution:**
- Check server logs
- Verify database is connected
- Check if all required dependencies are installed
- Make sure employee/allowance IDs exist

### Issue 5: **CORS Error (Browser)**
**Solution:**
- You're testing from a browser - use Postman app instead (not web version)
- Or configure CORS in Django settings

---

## 📝 TESTING WORKFLOW EXAMPLE

**Step 1: Setup (One time)**
1. Create collection "HRMS Payroll APIs"
2. Create environment "HRMS Dev"
3. Get JWT token and save to `{{token}}`

**Step 2: Test Basic Setup**
1. Create Allowances (HRA, MA, etc.)
2. Create Deductions (PF, IT, etc.)
3. Create Salary Structure for employee

**Step 3: Test Calculations**
1. Get Payroll Preview
2. Calculate Tax
3. Calculate Overtime
4. Apply Allowances & Deductions

**Step 4: Test Payroll Run**
1. Create Draft Payroll Run
2. Test Single Employee Payroll
3. Make Manual Adjustments

**Step 5: Test Payslips**
1. Generate Payslips
2. Download PDF
3. Email Payslips

**Step 6: Test Reports**
1. Get Payroll Summary
2. Get Tax Report
3. Get Audit Trail

---

## 🎯 QUICK REFERENCE

### Base URL
```
http://localhost:8000/api/payroll
```

### Headers (All Requests)
```
Authorization: Bearer {{token}}
Content-Type: application/json
```

### Common Query Parameters
```
?employee_id=1
?month=2025-12-01
?from_date=2025-01-01
?to_date=2025-12-31
?payroll_run_id=1
```

### Common HTTP Status Codes
```
200 OK              - Success
201 Created         - Resource created
204 No Content      - Deleted successfully
400 Bad Request     - Invalid input
401 Unauthorized    - Auth token missing/invalid
403 Forbidden       - Permission denied
404 Not Found       - Resource not found
500 Server Error    - Server issue
```

---

## 💡 PRO TIPS

✅ **Use environment variables** for frequently changing values
✅ **Save successful responses** as examples
✅ **Create folders** to organize requests by category
✅ **Use Pre-request Scripts** to set default headers
✅ **Use Tests tab** to validate responses
✅ **Create a test runner** to automate testing
✅ **Export collection** to backup or share with team

---

**Happy Testing! 🚀**

Last Updated: December 15, 2025
Version: 1.0
Status: Complete and Ready to Use

## ❓ TROUBLESHOOTING

### Common Errors

#### **404 Not Found**
- **Cause:** Incorrect URL or trailing slashes.
- **Solution:** 
  1. Check your `base_url` variable. It should be `http://localhost:8000/api/payroll` (**without** a slash at the end).
  2. Check your request URL. It should be `{{base_url}}/report-templates/`.
  3. Ensure you don't have a double slash like `.../api/payroll//report-templates/`.
  4. Open the **Postman Console** (View > Show Postman Console) to see the exact URL being sent.

#### **401 Unauthorized**
- **Cause:** Token expired or missing.
- **Solution:**
  1. Login again via `POST /auth/login/`.
  2. Copy the new `access` token.
  3. Update the `token` variable in your environment.
  4. Save the environment.
