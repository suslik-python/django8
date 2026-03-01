from django.shortcuts import redirect, render
from .forms import ProductForm

def main_page(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save() # создаст ТОВАР
            return redirect("main_page")
    else:
        form = ProductForm()
        
    context = {
        'form': form
    }

    return render(request, 'index.html', context)