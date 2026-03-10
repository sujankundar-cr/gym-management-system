from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Sum
from django.utils import timezone
from datetime import date, timedelta
from .models import Member, Trainer, Equipment, Plan, Payment, Enquiry
from .forms import MemberForm, TrainerForm, EquipmentForm, PlanForm, PaymentForm, EnquiryForm


# ── Dashboard ─────────────────────────────────────────────────────────────────
@login_required
def dashboard(request):
    today = date.today()
    total_members = Member.objects.count()
    active_members = Member.objects.filter(status='active').count()
    total_trainers = Trainer.objects.filter(is_active=True).count()
    total_equipment = Equipment.objects.count()
    new_enquiries = Enquiry.objects.filter(status='new').count()
    monthly_revenue = Payment.objects.filter(
        payment_date__month=today.month,
        payment_date__year=today.year,
        status='paid'
    ).aggregate(total=Sum('amount'))['total'] or 0

    expiring_soon = Member.objects.filter(
        expiry_date__range=[today, today + timedelta(days=7)],
        status='active'
    )
    recent_payments = Payment.objects.select_related('member', 'plan').order_by('-payment_date')[:5]
    recent_enquiries = Enquiry.objects.order_by('-created_at')[:5]

    context = {
        'total_members': total_members,
        'active_members': active_members,
        'total_trainers': total_trainers,
        'total_equipment': total_equipment,
        'new_enquiries': new_enquiries,
        'monthly_revenue': monthly_revenue,
        'expiring_soon': expiring_soon,
        'recent_payments': recent_payments,
        'recent_enquiries': recent_enquiries,
    }
    return render(request, 'gym_app/dashboard.html', context)


# ── Members ───────────────────────────────────────────────────────────────────
@login_required
def member_list(request):
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    members = Member.objects.select_related('plan', 'trainer').all()
    if query:
        members = members.filter(name__icontains=query) | members.filter(email__icontains=query)
    if status:
        members = members.filter(status=status)
    return render(request, 'gym_app/member_list.html', {'members': members, 'query': query, 'status': status})


@login_required
def member_add(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Member added successfully!')
            return redirect('member_list')
    else:
        form = MemberForm()
    return render(request, 'gym_app/member_form.html', {'form': form, 'title': 'Add Member'})


@login_required
def member_edit(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Member updated successfully!')
            return redirect('member_list')
    else:
        form = MemberForm(instance=member)
    return render(request, 'gym_app/member_form.html', {'form': form, 'title': 'Edit Member'})


@login_required
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        messages.success(request, 'Member deleted successfully!')
        return redirect('member_list')
    return render(request, 'gym_app/confirm_delete.html', {'object': member, 'type': 'Member'})


@login_required
def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    payments = member.payments.order_by('-payment_date')
    return render(request, 'gym_app/member_detail.html', {'member': member, 'payments': payments})


# ── Trainers ──────────────────────────────────────────────────────────────────
@login_required
def trainer_list(request):
    trainers = Trainer.objects.annotate(member_count=Count('member')).all()
    return render(request, 'gym_app/trainer_list.html', {'trainers': trainers})


@login_required
def trainer_add(request):
    if request.method == 'POST':
        form = TrainerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Trainer added successfully!')
            return redirect('trainer_list')
    else:
        form = TrainerForm()
    return render(request, 'gym_app/trainer_form.html', {'form': form, 'title': 'Add Trainer'})


@login_required
def trainer_edit(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    if request.method == 'POST':
        form = TrainerForm(request.POST, instance=trainer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Trainer updated successfully!')
            return redirect('trainer_list')
    else:
        form = TrainerForm(instance=trainer)
    return render(request, 'gym_app/trainer_form.html', {'form': form, 'title': 'Edit Trainer'})


@login_required
def trainer_delete(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    if request.method == 'POST':
        trainer.delete()
        messages.success(request, 'Trainer deleted successfully!')
        return redirect('trainer_list')
    return render(request, 'gym_app/confirm_delete.html', {'object': trainer, 'type': 'Trainer'})


# ── Equipment ─────────────────────────────────────────────────────────────────
@login_required
def equipment_list(request):
    equipment = Equipment.objects.all()
    return render(request, 'gym_app/equipment_list.html', {'equipment': equipment})


@login_required
def equipment_add(request):
    if request.method == 'POST':
        form = EquipmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipment added successfully!')
            return redirect('equipment_list')
    else:
        form = EquipmentForm()
    return render(request, 'gym_app/equipment_form.html', {'form': form, 'title': 'Add Equipment'})


@login_required
def equipment_edit(request, pk):
    item = get_object_or_404(Equipment, pk=pk)
    if request.method == 'POST':
        form = EquipmentForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipment updated successfully!')
            return redirect('equipment_list')
    else:
        form = EquipmentForm(instance=item)
    return render(request, 'gym_app/equipment_form.html', {'form': form, 'title': 'Edit Equipment'})


@login_required
def equipment_delete(request, pk):
    item = get_object_or_404(Equipment, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Equipment deleted!')
        return redirect('equipment_list')
    return render(request, 'gym_app/confirm_delete.html', {'object': item, 'type': 'Equipment'})


# ── Plans ─────────────────────────────────────────────────────────────────────
@login_required
def plan_list(request):
    plans = Plan.objects.annotate(member_count=Count('member')).all()
    return render(request, 'gym_app/plan_list.html', {'plans': plans})


@login_required
def plan_add(request):
    if request.method == 'POST':
        form = PlanForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plan added successfully!')
            return redirect('plan_list')
    else:
        form = PlanForm()
    return render(request, 'gym_app/plan_form.html', {'form': form, 'title': 'Add Plan'})


@login_required
def plan_edit(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    if request.method == 'POST':
        form = PlanForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plan updated!')
            return redirect('plan_list')
    else:
        form = PlanForm(instance=plan)
    return render(request, 'gym_app/plan_form.html', {'form': form, 'title': 'Edit Plan'})


@login_required
def plan_delete(request, pk):
    plan = get_object_or_404(Plan, pk=pk)
    if request.method == 'POST':
        plan.delete()
        messages.success(request, 'Plan deleted!')
        return redirect('plan_list')
    return render(request, 'gym_app/confirm_delete.html', {'object': plan, 'type': 'Plan'})


# ── Payments ──────────────────────────────────────────────────────────────────
@login_required
def payment_list(request):
    payments = Payment.objects.select_related('member', 'plan').order_by('-payment_date')
    total = payments.filter(status='paid').aggregate(t=Sum('amount'))['t'] or 0
    return render(request, 'gym_app/payment_list.html', {'payments': payments, 'total': total})


@login_required
def payment_add(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payment recorded successfully!')
            return redirect('payment_list')
    else:
        form = PaymentForm()
    return render(request, 'gym_app/payment_form.html', {'form': form, 'title': 'Record Payment'})


@login_required
def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        messages.success(request, 'Payment record deleted!')
        return redirect('payment_list')
    return render(request, 'gym_app/confirm_delete.html', {'object': payment, 'type': 'Payment'})


# ── Enquiries ─────────────────────────────────────────────────────────────────
@login_required
def enquiry_list(request):
    enquiries = Enquiry.objects.all().order_by('-created_at')
    return render(request, 'gym_app/enquiry_list.html', {'enquiries': enquiries})


@login_required
def enquiry_add(request):
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Enquiry added!')
            return redirect('enquiry_list')
    else:
        form = EnquiryForm()
    return render(request, 'gym_app/enquiry_form.html', {'form': form, 'title': 'Add Enquiry'})


@login_required
def enquiry_update(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST':
        form = EnquiryForm(request.POST, instance=enquiry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Enquiry updated!')
            return redirect('enquiry_list')
    else:
        form = EnquiryForm(instance=enquiry)
    return render(request, 'gym_app/enquiry_form.html', {'form': form, 'title': 'Update Enquiry'})


@login_required
def enquiry_delete(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST':
        enquiry.delete()
        messages.success(request, 'Enquiry deleted!')
        return redirect('enquiry_list')
    return render(request, 'gym_app/confirm_delete.html', {'object': enquiry, 'type': 'Enquiry'})
