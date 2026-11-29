from django.views import View
from django.http import HttpResponse, HttpRequest

from django.shortcuts import render


def function_based_view(request):
    return HttpResponse("Hello world")


class ClassBasedView(View):
    def get(self, request: HttpRequest):
        print('Метод запроса: ')
        print(type(request.FILES))
        return HttpResponse("Hello world")