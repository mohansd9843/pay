from django.db import models
from django.conf import settings
from decimal import Decimal

User = settings.AUTH_USER_MODEL


class Allowance(models.Model):
    """Allowance types that can be applied to employees"""
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, null=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    percentage = models.BooleanField(default=False)  # True => amount is % of basic
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Deduction(models.Model):
    """Deduction types that can be applied to employees"""
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, null=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    percentage = models.BooleanField(default=False)  # True => amount is % of basic
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class SalaryStructure(models.Model):
    """Salary structure for an employee with allowances and deductions"""
    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name="payroll_salary_structures")
    basic_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    allowances = models.ManyToManyField(Allowance, blank=True, related_name='salary_structures')
    deductions = models.ManyToManyField(Deduction, blank=True, related_name='salary_structures')
    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee.email} - SalaryStructure"

    class Meta:
        ordering = ['-created_at']


class PayrollRun(models.Model):
    """Monthly payroll run"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('processed', 'Processed'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ]

    month = models.DateField(help_text="First day of the month")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    total_amount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    processed_on = models.DateTimeField(null=True, blank=True)
    paid_on = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"PayrollRun {self.month.strftime('%B %Y')} [{self.status}]"

    class Meta:
        ordering = ['-month']
        unique_together = ['month']


class Payslip(models.Model):
    """Individual employee payslip"""
    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payroll_payslips')
    payroll_run = models.ForeignKey(PayrollRun, on_delete=models.CASCADE, related_name='payslips')
    
    # Earnings
    basic = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_allowances = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    gross_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    # Deductions
    total_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    # Net Salary
    net_salary = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    
    # Additional fields
    working_days = models.IntegerField(default=26)
    present_days = models.IntegerField(default=26)
    absent_days = models.IntegerField(default=0)
    overtime_hours = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    overtime_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    bonus = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    # Files and status
    pdf_file = models.FileField(upload_to='payslips/', null=True, blank=True)
    manual_adjustments = models.JSONField(null=True, blank=True, help_text="Store manual adjustments history")
    is_sent = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payslip {self.employee.email} - {self.payroll_run}"

    class Meta:
        ordering = ['-payroll_run__month']
        unique_together = ['employee', 'payroll_run']


class PayslipDetail(models.Model):
    """Detailed breakdown of allowances and deductions in a payslip"""
    payslip = models.ForeignKey(Payslip, on_delete=models.CASCADE, related_name='details')
    allowance = models.ForeignKey(Allowance, on_delete=models.SET_NULL, null=True, blank=True)
    deduction = models.ForeignKey(Deduction, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    is_allowance = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.payslip} - {self.description}"

    class Meta:
        ordering = ['-payslip']


class PayrollAudit(models.Model):
    """Audit trail for payroll changes"""
    payroll_run = models.ForeignKey(PayrollRun, on_delete=models.CASCADE, related_name='audits', null=True, blank=True)
    payslip = models.ForeignKey(Payslip, on_delete=models.CASCADE, related_name='audits', null=True, blank=True)
    action = models.CharField(max_length=100, help_text="e.g., 'created', 'updated', 'processed', 'paid'")
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    old_values = models.JSONField(null=True, blank=True)
    new_values = models.JSONField(null=True, blank=True)
    description = models.TextField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} - {self.timestamp}"

    class Meta:
        ordering = ['-timestamp']


class PayslipTemplate(models.Model):
    """Template for customizing payslip format and fields"""
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    company_name = models.CharField(max_length=200, blank=True, null=True)
    company_logo = models.ImageField(upload_to='templates/', blank=True, null=True)
    template_fields = models.JSONField(
        default=dict,
        help_text="JSON object defining which fields to show on payslip"
    )
    include_allowances = models.BooleanField(default=True)
    include_deductions = models.BooleanField(default=True)
    include_overtime = models.BooleanField(default=True)
    include_bonus = models.BooleanField(default=True)
    footer_text = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class ReportTemplate(models.Model):
    """Template for generating custom payroll reports"""
    REPORT_TYPE_CHOICES = [
        ('payroll_summary', 'Payroll Summary'),
        ('tax_report', 'Tax Report'),
        ('attendance_report', 'Attendance Report'),
        ('leave_report', 'Leave Report'),
        ('custom', 'Custom Report'),
    ]

    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    report_type = models.CharField(max_length=50, choices=REPORT_TYPE_CHOICES)
    report_fields = models.JSONField(
        default=dict,
        help_text="JSON object defining fields to include in report"
    )
    filters = models.JSONField(
        default=dict,
        help_text="JSON object defining default filters"
    )
    sort_by = models.CharField(max_length=100, blank=True, null=True)
    group_by = models.CharField(max_length=100, blank=True, null=True)
    include_charts = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class TaxBracket(models.Model):
    """Tax brackets that can vary by year/month - allows flexible tax calculation"""
    FREQUENCY_CHOICES = [
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
        ('biannual', 'Bi-Annual'),
    ]
    
    name = models.CharField(max_length=100, help_text="e.g., 'FY 2025', 'Jan 2025'")
    effective_from = models.DateField(help_text="Date this tax bracket becomes effective")
    effective_to = models.DateField(null=True, blank=True, help_text="Date this bracket ends (null = ongoing)")
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES, default='yearly')
    
    # Tax bracket data: stored as JSON list of {min, max, rate} objects
    # Example: [
    #   {"min": 0, "max": 250000, "rate": 0},
    #   {"min": 250000, "max": 500000, "rate": 0.05},
    #   {"min": 500000, "max": 1000000, "rate": 0.2},
    #   {"min": 1000000, "max": null, "rate": 0.3}
    # ]
    tax_slabs = models.JSONField(
        default=list,
        help_text="Array of tax brackets with min, max, and rate (percentage as decimal)"
    )
    
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.effective_from.year})"

    class Meta:
        ordering = ['-effective_from']
        verbose_name_plural = "Tax Brackets"
