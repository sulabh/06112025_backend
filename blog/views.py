from django.shortcuts import render
from django.http import JsonResponse
from .models import Blog, Quiz, Option, Condition

def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'blog/blog_list.html', {'blogs': blogs})

def blog_api(request):
    blogs = Blog.objects.all().order_by('-created_at')
    data = list(blogs.values('id', 'title', 'short_description', 'post_color', 'thumbnail_url', 'result_img1', 'result_img2', 'result_img3', 'referrer_url', 'script_tag', 'created_at', 'updated_at'))
    return JsonResponse(data, safe=False)

def quiz_api(request):
    quizzes = Quiz.objects.all().order_by('serial_number')
    data = []
    for quiz in quizzes:
        options_data = []
        for option in Option.objects.filter(quiz_serial_number=quiz.serial_number).order_by('order'):
            params = {pv.parameter.parameter_code: pv.value for pv in option.parameter_values.all()}
            options_data.append({
                'text': option.text,
                'parameters': params
            })
        data.append({
            'id': quiz.id,
            'serial_number': quiz.serial_number,
            'question': quiz.question,
            'options': options_data,
            'created_at': quiz.created_at,
            'updated_at': quiz.updated_at,
        })
    return JsonResponse(data, safe=False)

def conditions_api(request):
    conditions = Condition.objects.all().order_by('created_at')
    data = [{'id': c.id, 'text': str(c), 'redirect': c.redirect.title} for c in conditions]
    return JsonResponse(data, safe=False)
