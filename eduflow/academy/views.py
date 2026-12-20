from django.shortcuts import render, get_object_or_404

from .models import Course

def home(request):
    courses = Course.objects.all()
    # courses = Course.objects.select_related('teacher').prefetch_related('lessons')
    featured_courses = courses.order_by('created_at')[:3]
    context = {
        'featured_courses': featured_courses,
        'course_count': courses.count()
    }
    return render(request, 'academy/home.html', context)

def course_list(request):
    courses = Course.objects.all()
    # courses = Course.objects.select_related('teacher').prefetch_related('lessons')
    query = request.GET.get('q', '').strip()
    if query:
        courses = courses.filter(title__icontains=query)

    return render(request, 'academy/course_list.html', {
      'courses': courses.order_by('created_at'),
      'query': query
    })

def course_detail(request, course_id):
    course = get_object_or_404(
        Course.objects.select_related('teacher').prefetch_related('lessons'),
        id=course_id
    )
    return render(request, 'academy/course_detail.html', {'course':course})


