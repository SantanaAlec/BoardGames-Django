from django.shortcuts import render

# Create your views here.
def board_view(request):
    return render(request, 'board.html')