from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.contrib import messages

from .forms import OrderForm, ContactForm
from .models import Order


# Home page
def home(request):
    return render(request, 'store/home.html')  # Correct template path


# Show list of orders (admin or public)
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'store/order_list.html', {'orders': orders})


# Show a single order
def order_detail(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    return render(request, 'store/order_detail.html', {'order': order})


# Place a new order
def place_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()

            # Email subject
            subject = f'Order Confirmation - {order.order_id}'

            # Render plain-text & HTML email templates
            plain_message = render_to_string('store/emails/order_confirmation.txt', {'order': order})
            html_message = render_to_string('store/emails/order_confirmation.html', {'order': order})

            # Send confirmation to customer
            send_mail(
                subject,
                plain_message,
                settings.DEFAULT_FROM_EMAIL,
                [order.email],
                fail_silently=False,
                html_message=html_message,
            )

            # Notify admin
            admin_subject = f'New Order Received - {order.order_id}'
            admin_body = f'Order {order.order_id} received for {order.user_name} — total {order.total_amount}'
            send_mail(admin_subject, admin_body, settings.DEFAULT_FROM_EMAIL, [settings.ADMIN_EMAIL])

            return redirect('order_success', order_id=order.order_id)
    else:
        form = OrderForm()

    return render(request, 'store/order_form.html', {'form': form})


# Order success page
def order_success(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    return render(request, 'store/order_success.html', {'order': order})


# Contact form
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message_text = form.cleaned_data['message']

            # Email admin
            subject = f'Customer Query from {name}'
            body = f'From: {name} <{email}>\n\n{message_text}'
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [settings.ADMIN_EMAIL])

            messages.success(request, 'Your message has been sent. We will contact you shortly.')
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'store/contact.html', {'form': form})
