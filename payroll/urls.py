from django.urls import path
from . import views

app_name = 'payroll'

urlpatterns = [
    # Allowances Management
    path('allowances/', views.AllowanceListCreateView.as_view(), name='allowances-list-create'),
    path('allowances/<int:pk>/', views.AllowanceRetrieveUpdateView.as_view(), name='allowance-detail'),

    # Deductions Management
    path('deductions/', views.DeductionListCreateView.as_view(), name='deductions-list-create'),
    path('deductions/<int:pk>/', views.DeductionRetrieveUpdateView.as_view(), name='deduction-detail'),

    # Salary Structures
    path('salary-structures/', views.SalaryStructureListCreateView.as_view(), name='salary-structures'),
    path('salary-structures/<int:pk>/', views.SalaryStructureRetrieveUpdateView.as_view(), name='salary-structure-detail'),

    # Payslip Templates
    path('payslip-templates/', views.PayslipTemplateListCreateView.as_view(), name='payslip-templates-list'),
    path('payslip-templates/<int:pk>/', views.PayslipTemplateRetrieveUpdateView.as_view(), name='payslip-template-detail'),

    # Report Templates
    path('report-templates/', views.ReportTemplateListCreateView.as_view(), name='report-templates-list'),
    path('report-templates/<int:pk>/', views.ReportTemplateRetrieveUpdateView.as_view(), name='report-template-detail'),

    # Payroll Calculations
    path('calculation/preview/', views.PayrollCalculationPreviewView.as_view(), name='payroll-preview'),
    path('calculate/', views.PayrollCalculateView.as_view(), name='payroll-calculate'),
    path('apply-allowances/', views.ApplyAllowancesView.as_view(), name='apply-allowances'),
    path('apply-deductions/', views.ApplyDeductionsView.as_view(), name='apply-deductions'),
    path('tax-calculate/', views.TaxCalculateView.as_view(), name='tax-calc'),
    path('overtime/', views.OvertimeView.as_view(), name='overtime'),
    path('bonuses/', views.BonusesView.as_view(), name='bonuses'),

    # Payroll Runs
    path('tests/single-employee/', views.PayrollSingleEmployeeTestView.as_view(), name='payroll-test'),
    path('run-draft/', views.PayrollRunDraftCreateView.as_view(), name='payroll-run-draft'),
    path('run-list/', views.PayrollRunListView.as_view(), name='payroll-run-list'),
    path('manual-adjustment/', views.ManualAdjustmentView.as_view(), name='manual-adjustment'),

    # Payslips
    path('payslips/generate/', views.PayslipGenerateView.as_view(), name='payslips-generate'),
    path('payslips/<int:pk>/', views.PayslipRetrieveView.as_view(), name='payslip-detail'),
    path('payslips/<int:pk>/download/', views.PayslipDownloadView.as_view(), name='payslip-download'),
    path('payslips/email/', views.PayslipEmailView.as_view(), name='payslips-email'),

    # Integrations
    path('integrations/attendance/', views.IntegrationsAttendanceView.as_view(), name='integrations-attendance'),
    path('integrations/leave/', views.IntegrationsLeaveView.as_view(), name='integrations-leave'),
    path('integrations/bank-export/', views.BankExportView.as_view(), name='integrations-bank-export'),

    # Reports
    path('reports/payroll-summary/', views.PayrollSummaryReportView.as_view(), name='reports-payroll-summary'),
    path('reports/tax/', views.TaxReportView.as_view(), name='reports-tax'),
    path('reports/audit-trails/', views.AuditTrailReportView.as_view(), name='reports-audit-trails'),

    # Role Management
    path('roles/', views.RolesListView.as_view(), name='roles'),
    path('roles/<int:pk>/permissions/', views.RolePermissionsView.as_view(), name='role-permissions'),

    # Tax Brackets (Month-based Configuration)
    path('tax-brackets/', views.TaxBracketListCreateView.as_view(), name='tax-brackets-list'),
    path('tax-brackets/<int:pk>/', views.TaxBracketRetrieveUpdateView.as_view(), name='tax-bracket-detail'),
    path('tax-brackets/current/', views.CurrentTaxBracketView.as_view(), name='tax-bracket-current'),
]
