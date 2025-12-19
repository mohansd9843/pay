from rest_framework import serializers
from .models import (
    Allowance, Deduction, SalaryStructure, PayrollRun, 
    Payslip, PayslipDetail, PayrollAudit, PayslipTemplate, ReportTemplate
)
from accounts.models import User


class AllowanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Allowance
        fields = ['id', 'name', 'description', 'amount', 'percentage', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class DeductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Deduction
        fields = ['id', 'name', 'description', 'amount', 'percentage', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class SalaryStructureSerializer(serializers.ModelSerializer):
    allowances = AllowanceSerializer(many=True, read_only=True)
    deductions = DeductionSerializer(many=True, read_only=True)
    allowance_ids = serializers.PrimaryKeyRelatedField(
        queryset=Allowance.objects.all(),
        many=True,
        write_only=True,
        required=False
    )
    deduction_ids = serializers.PrimaryKeyRelatedField(
        queryset=Deduction.objects.all(),
        many=True,
        write_only=True,
        required=False
    )
    employee_name = serializers.CharField(source='employee.email', read_only=True)

    class Meta:
        model = SalaryStructure
        fields = [
            'id', 'employee', 'employee_name', 'basic_pay', 'allowances', 'deductions',
            'allowance_ids', 'deduction_ids', 'effective_from', 'effective_to',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def create(self, validated_data):
        allowance_ids = validated_data.pop('allowance_ids', [])
        deduction_ids = validated_data.pop('deduction_ids', [])
        salary_structure = SalaryStructure.objects.create(**validated_data)
        if allowance_ids:
            salary_structure.allowances.set(allowance_ids)
        if deduction_ids:
            salary_structure.deductions.set(deduction_ids)
        return salary_structure

    def update(self, instance, validated_data):
        allowance_ids = validated_data.pop('allowance_ids', None)
        deduction_ids = validated_data.pop('deduction_ids', None)
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        if allowance_ids is not None:
            instance.allowances.set(allowance_ids)
        if deduction_ids is not None:
            instance.deductions.set(deduction_ids)
        
        instance.save()
        return instance


class PayslipDetailSerializer(serializers.ModelSerializer):
    allowance_name = serializers.CharField(source='allowance.name', read_only=True)
    deduction_name = serializers.CharField(source='deduction.name', read_only=True)

    class Meta:
        model = PayslipDetail
        fields = ['id', 'allowance', 'allowance_name', 'deduction', 'deduction_name', 
                  'description', 'amount', 'is_allowance']
        read_only_fields = ['id']


class PayslipSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.email', read_only=True)
    payroll_month = serializers.CharField(source='payroll_run.month', read_only=True)
    details = PayslipDetailSerializer(many=True, read_only=True)

    class Meta:
        model = Payslip
        fields = [
            'id', 'employee', 'employee_name', 'payroll_run', 'payroll_month',
            'basic', 'total_allowances', 'gross_salary', 'total_deductions', 'tax',
            'net_salary', 'working_days', 'present_days', 'absent_days',
            'overtime_hours', 'overtime_pay', 'bonus', 'pdf_file',
            'manual_adjustments', 'is_sent', 'details', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'details']

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        # Ensure pdf_file is generated if missing (lazy generation)
        if not instance.pdf_file:
            from django.core.files.base import ContentFile
            file_content = f"Payslip for {instance.employee.email}\nNet Salary: {instance.net_salary}"
            instance.pdf_file.save(f"payslip_{instance.id}.pdf", ContentFile(file_content))
            instance.save()
            ret['pdf_file'] = instance.pdf_file.url if instance.pdf_file else None
        return ret


class PayrollRunSerializer(serializers.ModelSerializer):
    payslips = PayslipSerializer(many=True, read_only=True)
    payslip_count = serializers.SerializerMethodField()

    class Meta:
        model = PayrollRun
        fields = [
            'id', 'month', 'status', 'total_amount', 'notes',
            'payslips', 'payslip_count', 'created_at', 'updated_at',
            'processed_on', 'paid_on'
        ]
        read_only_fields = ['created_at', 'updated_at', 'total_amount', 'processed_on', 'paid_on']

    def get_payslip_count(self, obj):
        return obj.payslips.count()


class PayrollAuditSerializer(serializers.ModelSerializer):
    changed_by_email = serializers.CharField(source='changed_by.email', read_only=True)

    class Meta:
        model = PayrollAudit
        fields = [
            'id', 'payroll_run', 'payslip', 'action', 'changed_by',
            'changed_by_email', 'old_values', 'new_values', 'description', 'timestamp'
        ]
        read_only_fields = ['timestamp']


class PayrollCalculationRequestSerializer(serializers.Serializer):
    """Serializer for payroll calculation requests"""
    payroll_run_id = serializers.IntegerField()
    employee_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=False
    )


class PayrollPreviewSerializer(serializers.Serializer):
    """Serializer for payroll preview before processing"""
    employee_id = serializers.IntegerField()
    month = serializers.DateField()
    basic = serializers.DecimalField(max_digits=12, decimal_places=2)
    allowances = serializers.ListField(child=serializers.DictField())
    deductions = serializers.ListField(child=serializers.DictField())
    gross_salary = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_deductions = serializers.DecimalField(max_digits=12, decimal_places=2)
    net_salary = serializers.DecimalField(max_digits=12, decimal_places=2)


class ManualAdjustmentSerializer(serializers.Serializer):
    """Serializer for manual payslip adjustments"""
    payslip_id = serializers.IntegerField()
    adjustment_type = serializers.ChoiceField(choices=['allowance', 'deduction'])
    description = serializers.CharField(max_length=200)
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)


class PayslipTemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PayslipTemplate
        fields = [
            'id', 'name', 'description', 'company_name', 'company_logo',
            'template_fields', 'include_allowances', 'include_deductions',
            'include_overtime', 'include_bonus', 'footer_text', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'company_logo']


class ReportTemplateSerializer(serializers.ModelSerializer):
    created_by_email = serializers.CharField(source='created_by.email', read_only=True)

    class Meta:
        model = ReportTemplate
        fields = [
            'id', 'name', 'description', 'report_type', 'report_fields',
            'filters', 'sort_by', 'group_by', 'include_charts', 'is_active',
            'created_by', 'created_by_email', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
