from django.http import HttpResponse

def nombre(request):
    return HttpResponse("TaskManager Web \n En esta pagina vamos a realizar un administrador de tareas")

