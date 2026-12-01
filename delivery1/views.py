from django.shortcuts import render
from delivery1.models import User


from django.shortcuts import render



def signin(request):
    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = User.objects.get(
                username=username,
                password=password
            )

            return render(
                request,
                "delivery1/success.html",
                {"user": user}
            )

        except User.DoesNotExist:

            return render(
                request,
                "delivery1/fail.html"
            )

    return render(request, "delivery1/signin.html")

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']
        mobile = request.POST['mobile']
        address = request.POST['address']

        user = User(
            username=username,
            password=password,
            email=email,
            mobile=mobile,
            address=address
        )
        user.save()
    return render(request, 'delivery1/signup.html')


# Create your views here.
