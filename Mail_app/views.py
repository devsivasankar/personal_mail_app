from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login,authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.core.mail import send_mail, BadHeaderError
from django.core.mail import EmailMultiAlternatives
from django.utils.html import strip_tags
from .forms import *



def Signup_View(request):
    if request.method == 'POST':
        form = Signup_Form(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration Successfully Done...')
            return redirect('login')
    else:
        form = Signup_Form()
    return render(request,'signup.html',{'form':form})


def Login_View(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome {user.username}')
                return redirect('home')
            else:
                messages.error(request, 'Invalid Credientials')
        else:
            messages.error(request, 'Invalid Credientials')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form':form})


def Home_View(request):
    if request.method == "POST":
        form = Mail_Form(request.POST)
        if form.is_valid():
            mail_obj = form.save(commit=False)
            mail_obj.user_id = request.user  # Assumes user is logged in

            try:
                # Prepare email content
                subject = mail_obj.subject
                from_email = mail_obj.from_address
                to_email = [mail_obj.to_address]
                html_content = mail_obj.content
                text_content = strip_tags(mail_obj.content)

                # Create and send email
                email = EmailMultiAlternatives(subject, text_content, from_email, to_email)
                email.attach_alternative(html_content, "text/html")
                email.send()

                # Save to DB
                mail_obj.save()

                messages.success(request, "Email sent successfully!")
                return redirect("home")  # or the name of your home URL
            except Exception as e:
                messages.error(request, f"Error sending email: {str(e)}")
        else:
            messages.error(request, "Form is invalid.")
    else:
        form = Mail_Form()

    sent_mails = Mail_Model.objects.filter(user_id=request.user).order_by("-sent_at")
    return render(request, "home.html", {"mail_form": form, "sent_mails": sent_mails})




def Detail_View(request,pk):
    detail_mail = get_object_or_404(Mail_Model, pk=pk)

    return render(request, "details.html", {"detail_mail": detail_mail})



def Delete_view(request, pk):
    del_id = get_object_or_404(Mail_Model, pk=pk)
    if request.method == "POST":
        del_id.delete()
        messages.success(request, "Mail Successfully Deleted")
        return redirect("home")
    return render(request, "delete.html", {"del_id": del_id})