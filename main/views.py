from django.shortcuts import get_object_or_404, render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .models import ToDoList
from .serializers import ToDoSerializer
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

@method_decorator(csrf_exempt, name='dispatch')
class APIViewsToDoList(APIView):
    permission_classes = [AllowAny]
    # Получить список задач
    def get(self, request):
        todolist = ToDoList.objects.all()
        serializer = ToDoSerializer(todolist, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # Создать задачу
    def post(self, request):
        serializer = ToDoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Удалить задачу
    def delete(self, request, pk=None):
        todo = get_object_or_404(ToDoList, pk=pk)
        todo.delete()
        return Response({"message": "Task deleted"}, status=status.HTTP_204_NO_CONTENT)

    # Полностью обновить задачу
    def put(self, request, pk=None):
        todo = get_object_or_404(ToDoList, pk=pk)
        serializer = ToDoSerializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Частично обновить задачу
    def patch(self, request, pk=None):
        todo = get_object_or_404(ToDoList, pk=pk)
        serializer = ToDoSerializer(todo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Рендерим фронт
def index(request):
    return render(request, "index.html")
