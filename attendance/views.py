from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Attendance Recorder</h1><p>A simple app for recording who is present in class.</p>")

def about(request):
    return HttpResponse("<h1>About</h1><p>Attendance Recorder lets teachers log student attendance per session.</p>")

def detail(request, item_id):
    return HttpResponse(f"<h1>Item number {item_id}</h1>")

def detail(request, item_id):
    return HttpResponse(f"Attendance record number {item_id}")

def about(request):
    return HttpResponse("About our attendance system: it records who is present in class.")