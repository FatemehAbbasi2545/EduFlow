from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView, ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse
from django.utils.functional import cached_property

from .models import Course, Lesson
from .forms import CourseSearchForm, CourseForm, LessonForm

class HomeView(TemplateView):
    template_name = 'academy/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        courses = Course.objects.select_related('teacher').prefetch_related('lessons')
        featured_courses = courses.order_by('created_at')[:3]
        context['featured_courses'] = featured_courses
        context['course_count'] = courses.count()
        return context

    
class CourseListView(ListView):
    model = Course
    template_name = 'academy/course_list.html'
    context_object_name = 'courses'
    queryset = Course.objects.select_related('teacher').prefetch_related('lessons')
    ordering = 'created_at'

    def get_queryset(self):
        courses = super().get_queryset()
        self.search_form = CourseSearchForm(self.request.GET or None)
        self.query = ''
        if self.search_form.is_valid():
            self.query = self.search_form.cleaned_data['q']
        if self.query:
            courses = courses.filter(title__icontains=self.query)
        return courses

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.query
        return context


class CourseDetailView(DetailView):
    model = Course
    template_name = 'academy/course_detail.html'
    context_object_name = 'course'
    queryset = Course.objects.select_related('teacher').prefetch_related('lessons')
    pk_url_kwarg = 'course_id'


class TeacherRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        user = self.request.user
        return user.is_teacher or user.is_superuser
    

class CourseCreateView(TeacherRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    extra_context = {'heading': 'ساخت دوره'}
    template_name = 'academy/course_form.html'

    def form_valid(self, form):
        form.instance.teacher = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('course_detail', kwargs={'course_id': self.object.pk})


class LessonCreateView(TeacherRequiredMixin, CreateView):
    model = Lesson
    form_class = LessonForm
    extra_context = {'heading': 'افزودن درس'}
    template_name = 'academy/create_form.html.html'

    @cached_property
    def course(self):
        return get_object_or_404(
            Course, pk=self.kwargs['course_id'], teacher=self.request.user
        )

    def get_context_data(self, **kwargs):
        return super().get_context_data(course=self.course, **kwargs)

    def form_valid(self, form):
        form.instance.course = self.course
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('course_detail', kwargs={'course_id': self.course.pk})