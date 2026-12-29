from django import forms

from .models import Course, Lesson

class CourseSearchForm(forms.Form):
    q = forms.CharField(
        required=False,
        max_length=100,
        label='جست‌وجوی دوره',
        widget=forms.TextInput(
            attrs={
                'placeholder': 'عنوان دوره را وارد کنید'
            }
        )
    )


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description']
        labels = {
            'title': 'عنوان دوره',
            'description': 'توضیحات دوره'
        },
        widgets = {'description': forms.Textarea(attrs={'rows': 6})}

    def clean_title(self):
        title = self.cleaned_data['title']

        if len(title) < 5:
            raise forms.ValidationError('عنوان دوره باید حداقل 5 کاراکتر باشد.')

        return title


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ['title', 'content', 'order']
        labels = {
            'title': 'عنوان درس',
            'content': 'محتوای درس',
            'order': 'ترتیب درس'
        }