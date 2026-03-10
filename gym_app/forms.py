from django import forms
from .models import Member, Trainer, Equipment, Plan, Payment, Enquiry


class MemberForm(forms.ModelForm):
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    join_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    expiry_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))

    class Meta:
        model = Member
        fields = ['name', 'email', 'phone', 'gender', 'date_of_birth',
                  'address', 'plan', 'trainer', 'status', 'join_date', 'expiry_date']
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'form-control'}),
            'email':   forms.EmailInput(attrs={'class': 'form-control'}),
            'phone':   forms.TextInput(attrs={'class': 'form-control'}),
            'gender':  forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'plan':    forms.Select(attrs={'class': 'form-select'}),
            'trainer': forms.Select(attrs={'class': 'form-select'}),
            'status':  forms.Select(attrs={'class': 'form-select'}),
        }


class TrainerForm(forms.ModelForm):
    joined_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))

    class Meta:
        model = Trainer
        fields = ['name', 'email', 'phone', 'specialization', 'experience_years', 'is_active', 'joined_date']
        widgets = {
            'name':             forms.TextInput(attrs={'class': 'form-control'}),
            'email':            forms.EmailInput(attrs={'class': 'form-control'}),
            'phone':            forms.TextInput(attrs={'class': 'form-control'}),
            'specialization':   forms.Select(attrs={'class': 'form-select'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_active':        forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EquipmentForm(forms.ModelForm):
    purchase_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))

    class Meta:
        model = Equipment
        fields = ['name', 'brand', 'quantity', 'purchase_date', 'condition', 'purchase_price', 'description']
        widgets = {
            'name':           forms.TextInput(attrs={'class': 'form-control'}),
            'brand':          forms.TextInput(attrs={'class': 'form-control'}),
            'quantity':       forms.NumberInput(attrs={'class': 'form-control'}),
            'condition':      forms.Select(attrs={'class': 'form-select'}),
            'purchase_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'description':    forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class PlanForm(forms.ModelForm):
    class Meta:
        model = Plan
        fields = ['name', 'duration', 'price', 'description']
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-control'}),
            'duration':    forms.Select(attrs={'class': 'form-select'}),
            'price':       forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['member', 'plan', 'amount', 'method', 'status', 'transaction_id', 'notes']
        widgets = {
            'member':         forms.Select(attrs={'class': 'form-select'}),
            'plan':           forms.Select(attrs={'class': 'form-select'}),
            'amount':         forms.NumberInput(attrs={'class': 'form-control'}),
            'method':         forms.Select(attrs={'class': 'form-select'}),
            'status':         forms.Select(attrs={'class': 'form-select'}),
            'transaction_id': forms.TextInput(attrs={'class': 'form-control'}),
            'notes':          forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'phone', 'message', 'status']
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'form-control'}),
            'email':   forms.EmailInput(attrs={'class': 'form-control'}),
            'phone':   forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'status':  forms.Select(attrs={'class': 'form-select'}),
        }
