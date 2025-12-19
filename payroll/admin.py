from django.contrib import admin
from .models import (
    Allowance, Deduction, SalaryStructure, PayrollRun,
    Payslip, PayslipDetail, PayrollAudit, PayslipTemplate, ReportTemplate
)


@admin.register(Allowance)
class AllowanceAdmin(admin.ModelAdmin):
    list_display = ['name', 'amount', 'percentage', 'is_active', 'created_at']
    list_filter = ['is_active', 'percentage', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['-created_at']


@admin.register(Deduction)
class DeductionAdmin(admin.ModelAdmin):
    list_display = ['name', 'amount', 'percentage', 'is_active', 'created_at']
    list_filter = ['is_active', 'percentage', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['-created_at']


@admin.register(SalaryStructure)
class SalaryStructureAdmin(admin.ModelAdmin):
    list_display = ['employee', 'basic_pay', 'is_active', 'effective_from', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['employee__email', 'employee__first_name', 'employee__last_name']
    filter_horizontal = ['allowances', 'deductions']
    ordering = ['-created_at']


@admin.register(PayrollRun)
class PayrollRunAdmin(admin.ModelAdmin):
    list_display = ['month', 'status', 'total_amount', 'created_at', 'processed_on']
    list_filter = ['status', 'created_at', 'month']
    search_fields = ['month']
    readonly_fields = ['total_amount', 'created_at', 'updated_at']
    ordering = ['-month']


@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ['employee', 'payroll_run', 'basic', 'gross_salary', 'net_salary', 'is_sent']
    list_filter = ['is_sent', 'payroll_run__month', 'payroll_run__status']
    search_fields = ['employee__email', 'employee__first_name', 'employee__last_name']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-payroll_run__month']
    
    fieldsets = (
        ('Employee & Payroll', {
            'fields': ('employee', 'payroll_run')
        }),
        ('Earnings', {
            'fields': ('basic', 'total_allowances', 'gross_salary')
        }),
        ('Deductions', {
            'fields': ('total_deductions', 'tax')
        }),
        ('Net Salary', {
            'fields': ('net_salary',)
        }),
        ('Attendance', {
            'fields': ('working_days', 'present_days', 'absent_days')
        }),
        ('Additional', {
            'fields': ('overtime_hours', 'overtime_pay', 'bonus')
        }),
        ('Files & Status', {
            'fields': ('pdf_file', 'is_sent', 'manual_adjustments')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PayslipDetail)
class PayslipDetailAdmin(admin.ModelAdmin):
    list_display = ['payslip', 'description', 'amount', 'is_allowance']
    list_filter = ['is_allowance', 'payslip__payroll_run__month']
    search_fields = ['description', 'payslip__employee__email']
    ordering = ['-payslip__payroll_run__month']


@admin.register(PayrollAudit)
class PayrollAuditAdmin(admin.ModelAdmin):
    list_display = ['action', 'changed_by', 'timestamp']
    list_filter = ['action', 'timestamp']
    search_fields = ['action', 'changed_by__email', 'description']
    readonly_fields = ['timestamp', 'payroll_run', 'payslip', 'action', 'changed_by', 'old_values', 'new_values']
    ordering = ['-timestamp']
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(PayslipTemplate)
class PayslipTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'company_name', 'is_active', 'created_at']
    list_filter = ['is_active', 'include_allowances', 'include_deductions', 'created_at']
    search_fields = ['name', 'company_name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'description', 'company_name', 'company_logo')
        }),
        ('Template Settings', {
            'fields': ('template_fields', 'include_allowances', 'include_deductions', 'include_overtime', 'include_bonus')
        }),
        ('Footer', {
            'fields': ('footer_text',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ReportTemplate)
class ReportTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'report_type', 'created_by', 'is_active', 'created_at']
    list_filter = ['report_type', 'is_active', 'created_at']
    search_fields = ['name', 'description', 'created_by__email']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'description', 'report_type', 'created_by')
        }),
        ('Report Configuration', {
            'fields': ('report_fields', 'filters', 'sort_by', 'group_by', 'include_charts')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
