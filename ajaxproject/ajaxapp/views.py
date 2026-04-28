from django.shortcuts import render
from .models import Student
from django.http import JsonResponse

# Create your views here.
def base(request):
    return render(request, 'base.html')

def additem(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age= request.POST.get('age')
        email= request.POST.get('email') 
        item = Student(name=name, age=age,email=email)
        item.save()
        return JsonResponse({'success': True})
    
def getitems(request):
    items = Student.objects.all()
    data = [{'id':i.id,'name': i.name, 'age': i.age,'email':i.email} for i in items]
    return JsonResponse(data, safe=False)

def edititem(request):
    item_id = request.GET.get('id')
    item = Student.objects.get(id=item_id)
    data = {
        'id':item.id,
        'name': item.name,
        'age': item.age,
        'email': item.email,
    }
    return JsonResponse(data)

def updateitem(request):
    if request.method == 'POST':
        item_id = request.POST.get('id')
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        item = Student.objects.get(id=item_id)
        item.name = name
        item.age = age 
        item.email=email
        item.save()
        return JsonResponse({'success': True})
    
def deleteitem(request):
    if request.method == 'POST':
        item_id = request.POST.get('id')
        item = Student.objects.get(id=item_id)
        item.delete()
        return JsonResponse({'success': True})