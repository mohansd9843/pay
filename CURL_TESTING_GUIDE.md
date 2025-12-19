# 🖥️ Testing APIs with cURL Commands

Complete guide for testing all APIs from command line / terminal.

---

## 🚀 QUICK START

### Prerequisites
```bash
# You need:
1. curl (usually pre-installed)
2. A running Django server
3. Valid JWT token
4. Base URL: http://localhost:8000/api/payroll
```

### Step 1: Get Authentication Token

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@hrms.com",
    "password": "your_password"
  }'
```

**Response:**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user_id": 1,
  "email": "admin@hrms.com"
}
```

### Step 2: Save Token to Variable

**PowerShell (Windows):**
```powershell
$token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
$base_url = "http://localhost:8000/api/payroll"
```

**Bash (Linux/Mac):**
```bash
export TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
export BASE_URL="http://localhost:8000/api/payroll"
```

### Step 3: Test API

```bash
curl -X GET $BASE_URL/allowances/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json"
```

---

## 📋 API COMMANDS BY CATEGORY

### ============================================
### 1️⃣ ALLOWANCES MANAGEMENT
### ============================================

#### Create Allowance
```bash
curl -X POST http://localhost:8000/api/payroll/allowances/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "House Rent Allowance",
    "description": "Monthly house rent assistance",
    "amount": 25000.00,
    "percentage": false,
    "is_active": true
  }'
```

#### List All Allowances
```bash
curl -X GET http://localhost:8000/api/payroll/allowances/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Specific Allowance
```bash
curl -X GET http://localhost:8000/api/payroll/allowances/1/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Update Allowance
```bash
curl -X PUT http://localhost:8000/api/payroll/allowances/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "House Rent Allowance Updated",
    "amount": 30000.00
  }'
```

#### Delete Allowance
```bash
curl -X DELETE http://localhost:8000/api/payroll/allowances/1/ \
  -H "Authorization: Bearer $TOKEN"
```

---

### ============================================
### 2️⃣ DEDUCTIONS MANAGEMENT
### ============================================

#### Create Deduction
```bash
curl -X POST http://localhost:8000/api/payroll/deductions/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Provident Fund",
    "description": "Employee provident fund contribution",
    "amount": 10000.00,
    "percentage": false,
    "is_active": true
  }'
```

#### List All Deductions
```bash
curl -X GET http://localhost:8000/api/payroll/deductions/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Specific Deduction
```bash
curl -X GET http://localhost:8000/api/payroll/deductions/1/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Update Deduction
```bash
curl -X PUT http://localhost:8000/api/payroll/deductions/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Provident Fund Updated",
    "amount": 12000.00
  }'
```

#### Delete Deduction
```bash
curl -X DELETE http://localhost:8000/api/payroll/deductions/1/ \
  -H "Authorization: Bearer $TOKEN"
```

---

### ============================================
### 3️⃣ SALARY STRUCTURES
### ============================================

#### Create Salary Structure
```bash
curl -X POST http://localhost:8000/api/payroll/salary-structures/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "employee": 1,
    "basic_pay": 100000.00,
    "allowance_ids": [1, 2],
    "deduction_ids": [1],
    "effective_from": "2025-01-01",
    "effective_to": null,
    "is_active": true
  }'
```

#### List All Salary Structures
```bash
curl -X GET http://localhost:8000/api/payroll/salary-structures/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Specific Salary Structure
```bash
curl -X GET http://localhost:8000/api/payroll/salary-structures/1/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Update Salary Structure
```bash
curl -X PUT http://localhost:8000/api/payroll/salary-structures/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "basic_pay": 120000.00,
    "allowance_ids": [1, 2, 3]
  }'
```

#### Delete Salary Structure
```bash
curl -X DELETE http://localhost:8000/api/payroll/salary-structures/1/ \
  -H "Authorization: Bearer $TOKEN"
```

---

### ============================================
### 4️⃣ PAYROLL CALCULATIONS
### ============================================

#### Payroll Preview
```bash
curl -X GET "http://localhost:8000/api/payroll/calculation/preview/?employee_id=1&month=2025-12-01" \
  -H "Authorization: Bearer $TOKEN"
```

#### Calculate Payroll
```bash
curl -X POST http://localhost:8000/api/payroll/calculate/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payroll_run_id": 1,
    "employee_ids": [1, 2, 3]
  }'
```

#### Apply Allowances
```bash
curl -X POST http://localhost:8000/api/payroll/apply-allowances/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payslip_id": 1,
    "allowances": [
      {"allowance_id": 1, "amount": 25000.00},
      {"allowance_id": 2, "amount": 5000.00}
    ]
  }'
```

#### Apply Deductions
```bash
curl -X POST http://localhost:8000/api/payroll/apply-deductions/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payslip_id": 1,
    "deductions": [
      {"deduction_id": 1, "amount": 10000.00}
    ]
  }'
```

#### Calculate Tax
```bash
curl -X POST http://localhost:8000/api/payroll/tax-calculate/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "gross_salary": 130000.00,
    "employee_id": 1,
    "month": "2025-12-01"
  }'
```

#### Calculate Overtime
```bash
curl -X POST http://localhost:8000/api/payroll/overtime/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payslip_id": 1,
    "overtime_hours": 10,
    "hourly_rate": 500.00,
    "monthly_hours": 208
  }'
```

#### Calculate Bonuses
```bash
curl -X POST http://localhost:8000/api/payroll/bonuses/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payslip_id": 1,
    "bonus_amount": 15000.00,
    "bonus_type": "performance"
  }'
```

---

### ============================================
### 5️⃣ PAYROLL RUNS
### ============================================

#### Create Draft Payroll Run
```bash
curl -X POST http://localhost:8000/api/payroll/run-draft/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "month": "2025-12-01",
    "status": "draft",
    "notes": "December 2025 payroll"
  }'
```

#### List Payroll Runs
```bash
curl -X GET http://localhost:8000/api/payroll/run-list/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Test Single Employee Payroll
```bash
curl -X POST http://localhost:8000/api/payroll/tests/single-employee/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payroll_run_id": 1,
    "employee_id": 1
  }'
```

#### Manual Adjustment
```bash
curl -X POST http://localhost:8000/api/payroll/manual-adjustment/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payslip_id": 1,
    "adjustment_type": "allowance",
    "description": "Performance bonus",
    "amount": 5000.00
  }'
```

---

### ============================================
### 6️⃣ PAYSLIPS
### ============================================

#### Generate Payslips
```bash
curl -X POST http://localhost:8000/api/payroll/payslips/generate/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payroll_run_id": 1
  }'
```

#### Get Specific Payslip
```bash
curl -X GET http://localhost:8000/api/payroll/payslips/1/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Download Payslip PDF
```bash
curl -X GET http://localhost:8000/api/payroll/payslips/1/download/ \
  -H "Authorization: Bearer $TOKEN" \
  -o payslip_1.pdf
```

#### Email Payslip
```bash
curl -X POST http://localhost:8000/api/payroll/payslips/email/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payslip_ids": [1, 2, 3]
  }'
```

---

### ============================================
### 7️⃣ TAX BRACKETS
### ============================================

#### Create Tax Bracket
```bash
curl -X POST http://localhost:8000/api/payroll/tax-brackets/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "FY 2025-26 Tax Brackets",
    "effective_from": "2025-04-01",
    "effective_to": "2026-03-31",
    "frequency": "yearly",
    "tax_slabs": [
      {"min_range": 0, "max_range": 250000, "rate": 0.0},
      {"min_range": 250000, "max_range": 500000, "rate": 0.05},
      {"min_range": 500000, "max_range": 1000000, "rate": 0.20},
      {"min_range": 1000000, "max_range": null, "rate": 0.30}
    ],
    "is_active": true
  }'
```

#### List Tax Brackets
```bash
curl -X GET http://localhost:8000/api/payroll/tax-brackets/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Specific Tax Bracket
```bash
curl -X GET http://localhost:8000/api/payroll/tax-brackets/1/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Update Tax Bracket
```bash
curl -X PUT http://localhost:8000/api/payroll/tax-brackets/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "effective_to": "2025-12-31"
  }'
```

#### Delete Tax Bracket
```bash
curl -X DELETE http://localhost:8000/api/payroll/tax-brackets/1/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Current Tax Bracket
```bash
curl -X GET http://localhost:8000/api/payroll/tax-brackets/current/ \
  -H "Authorization: Bearer $TOKEN"
```

---

### ============================================
### 8️⃣ INTEGRATIONS
### ============================================

#### Attendance Integration
```bash
curl -X GET "http://localhost:8000/api/payroll/integrations/attendance/?employee_id=1&month=2025-12-01" \
  -H "Authorization: Bearer $TOKEN"
```

#### Leave Integration
```bash
curl -X GET "http://localhost:8000/api/payroll/integrations/leave/?employee_id=1&month=2025-12-01" \
  -H "Authorization: Bearer $TOKEN"
```

#### Bank Export
```bash
curl -X POST http://localhost:8000/api/payroll/integrations/bank-export/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payroll_run_id": 1,
    "format": "neft"
  }'
```

---

### ============================================
### 9️⃣ REPORTS
### ============================================

#### Payroll Summary Report
```bash
curl -X GET "http://localhost:8000/api/payroll/reports/payroll-summary/?month=2025-12-01" \
  -H "Authorization: Bearer $TOKEN"
```

#### Tax Report
```bash
curl -X GET "http://localhost:8000/api/payroll/reports/tax/?from_date=2025-01-01&to_date=2025-12-31" \
  -H "Authorization: Bearer $TOKEN"
```

#### Audit Trail Report
```bash
curl -X GET "http://localhost:8000/api/payroll/reports/audit-trails/?payroll_run_id=1" \
  -H "Authorization: Bearer $TOKEN"
```

---

### ============================================
### 1️⃣0️⃣ ROLES & PERMISSIONS
### ============================================

#### List All Roles
```bash
curl -X GET http://localhost:8000/api/payroll/roles/ \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Role Permissions
```bash
curl -X GET http://localhost:8000/api/payroll/roles/1/permissions/ \
  -H "Authorization: Bearer $TOKEN"
```

---

## 🔧 USEFUL CURL OPTIONS

### Pretty Print JSON Response
```bash
curl -X GET ... | python -m json.tool
```

### Save Response to File
```bash
curl -X GET ... -o response.json
```

### Save Headers to File
```bash
curl -X GET ... -D headers.txt
```

### Show Response Headers Only
```bash
curl -X GET ... -I
```

### Show Verbose Output (for debugging)
```bash
curl -X GET ... -v
```

### Add Custom Headers
```bash
curl -X GET ... \
  -H "Authorization: Bearer $TOKEN" \
  -H "Custom-Header: value"
```

### Send File Content
```bash
curl -X POST ... -d @filename.json
```

### Specify Connection Timeout
```bash
curl -X GET ... --max-time 10
```

---

## 📊 BATCH TESTING SCRIPT

### PowerShell (Windows)

```powershell
# Set variables
$token = "your_jwt_token"
$base_url = "http://localhost:8000/api/payroll"

# Function to make API call
function Test-API {
    param(
        [string]$method,
        [string]$endpoint,
        [string]$body
    )
    
    $url = "$base_url$endpoint"
    $headers = @{
        "Authorization" = "Bearer $token"
        "Content-Type" = "application/json"
    }
    
    if ($method -eq "GET") {
        $response = Invoke-RestMethod -Uri $url -Headers $headers -Method Get
    } else {
        $response = Invoke-RestMethod -Uri $url -Headers $headers -Method $method -Body $body
    }
    
    return $response | ConvertTo-Json | Write-Host
}

# Test endpoints
Write-Host "Testing Allowances List..."
Test-API -method "GET" -endpoint "/allowances/"

Write-Host "Creating Allowance..."
$body = @{
    name = "Test Allowance"
    amount = 5000
    is_active = $true
} | ConvertTo-Json

Test-API -method "POST" -endpoint "/allowances/" -body $body
```

### Bash (Linux/Mac)

```bash
#!/bin/bash

TOKEN="your_jwt_token"
BASE_URL="http://localhost:8000/api/payroll"

# Function to make API call
test_api() {
    local method=$1
    local endpoint=$2
    local data=$3
    
    if [ -z "$data" ]; then
        curl -X $method "$BASE_URL$endpoint" \
            -H "Authorization: Bearer $TOKEN"
    else
        curl -X $method "$BASE_URL$endpoint" \
            -H "Authorization: Bearer $TOKEN" \
            -H "Content-Type: application/json" \
            -d "$data"
    fi
}

# Test endpoints
echo "Testing Allowances List..."
test_api "GET" "/allowances/"

echo "Creating Allowance..."
test_api "POST" "/allowances/" '{
  "name": "Test Allowance",
  "amount": 5000,
  "is_active": true
}'
```

---

## 🐛 COMMON ERRORS & SOLUTIONS

### Error: 401 Unauthorized
```bash
# Problem: Invalid token
# Solution: Get new token
curl -X POST http://localhost:8000/api/auth/login/ \
  -d '{"email":"admin@hrms.com","password":"pass"}'
```

### Error: 404 Not Found
```bash
# Problem: Wrong endpoint URL
# Solution: Check URL spelling
# Before: /allowances (wrong)
# After:  /allowances/ (correct - note trailing slash)
```

### Error: 400 Bad Request
```bash
# Problem: Invalid JSON
# Solution: Validate JSON
# Before: {"name":"Test}  (missing closing quote)
# After:  {"name":"Test"} (valid)
```

### Error: Connection Refused
```bash
# Problem: Server not running
# Solution: Start Django server
# In terminal: python manage.py runserver
```

---

## 📈 PERFORMANCE TESTING

### Measure Response Time
```bash
curl -w "Total time: %{time_total}s\n" \
  -X GET http://localhost:8000/api/payroll/allowances/ \
  -H "Authorization: Bearer $TOKEN"
```

### Test Multiple Requests
```bash
time for i in {1..10}; do
  curl -s http://localhost:8000/api/payroll/allowances/ \
    -H "Authorization: Bearer $TOKEN" > /dev/null
done
```

---

## 💾 SAVE RESPONSES

### Save to JSON File with Timestamp
```bash
# PowerShell
$timestamp = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
curl -X GET http://localhost:8000/api/payroll/allowances/ \
  -H "Authorization: Bearer $TOKEN" | Out-File "allowances_$timestamp.json"

# Bash
timestamp=$(date +%Y-%m-%d_%H-%M-%S)
curl -X GET http://localhost:8000/api/payroll/allowances/ \
  -H "Authorization: Bearer $TOKEN" > "allowances_$timestamp.json"
```

---

## 🎯 QUICK REFERENCE

### Common HTTP Methods
- `GET` - Retrieve data
- `POST` - Create new data
- `PUT` - Update existing data
- `DELETE` - Remove data

### Common Status Codes
- `200` - OK (success)
- `201` - Created (resource created)
- `204` - No Content (deleted)
- `400` - Bad Request (invalid input)
- `401` - Unauthorized (auth failed)
- `404` - Not Found (resource missing)
- `500` - Server Error

### Headers Template
```bash
-H "Authorization: Bearer $TOKEN" \
-H "Content-Type: application/json" \
-H "Accept: application/json"
```

---

**Last Updated:** December 15, 2025  
**Version:** 1.0  
**Status:** Complete and Ready to Use
