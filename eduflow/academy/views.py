from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, TemplateView, ListView, DetailView

from .models import Course

class HomeView(TemplateView):
    template_name = 'academy/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        courses = Course.objects.select_related('teacher').prefetch_related('lessons')
        featured_courses = courses.order_by('created_at')[:3]
        context['featured_courses'] = featured_courses
        context['course_count'] = courses.count()
        return context

 
def course_list(request):
    courses = Course.objects.select_related('teacher').prefetch_related('lessons')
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



# class CourseListView(ListView):
#     model = Course
#     template_name = 'academy/course_list.html'
#     context_object_name = 'courses'

#     def get_queryset(self):
#         queryset = Course.objects.select_related('teacher').prefetch_related('lessons')
#         self.query = self.request.GET.get('q', '').strip()
#         if self.query:
#             queryset = queryset.filter(title__icontains=self.query)
#         return queryset.order_by('created_at')

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['query'] = self.query
#         return context


# class CourseDetailView(DetailView):
#     model = Course
#     template_name = 'academy/course_detail.html'
#     context_object_name = 'course'
#     queryset = Course.objects.select_related('teacher').prefetch_related('lessons')
#     pk_url_kwarg = 'course_id'
